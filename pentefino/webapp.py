"""Interface web local (http://127.0.0.1) para o Pente-fino. Só usa a biblioteca padrão."""
from __future__ import annotations

import json
import os
import subprocess
import sys
import threading
import time
import webbrowser
from collections import Counter
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import quote

import requests

from . import signatures
from .assets import IMAGES
from .client import UPLOAD_MAX, AuthError, QuotaExceeded, VTClient, VTError
from .db import Database
from .engine import apply_signatures, priority, process_item, usable_cache
from .paths import home_dir
from .indicators import check_indicator, classify, indicator_row
from .report import build_rows
from .scanner import DEFAULT_IGNORE, RISKY_EXTS, iter_files, load_env, sha256_file
from .webpage import PAGE

PICKER = r"""
import tkinter as tk
from tkinter import filedialog
r = tk.Tk()
r.withdraw()
r.attributes("-topmost", True)
r.lift()
r.focus_force()
print(filedialog.{fn}(title="{title}", parent=r) or "")
"""
DIALOGS = {"folder": ("askdirectory", "Escolha a pasta para escanear"),
           "file": ("askopenfilename", "Escolha o arquivo para escanear")}
NO_PICKER = "Seletor indisponível neste computador. Cole o caminho manualmente."


def _ask_path(kind):
    import tkinter as tk
    from tkinter import filedialog
    r = tk.Tk()
    r.withdraw()
    r.attributes("-topmost", True)
    try:
        fn, title = DIALOGS[kind]
        return getattr(filedialog, fn)(title=title, parent=r) or ""
    finally:
        r.destroy()


def pick_path(kind="folder"):
    """Abre o seletor nativo de arquivo ou pasta e devolve (caminho, erro)."""
    if getattr(sys, "frozen", False):  # no .exe não existe "python -c": usa o tkinter direto
        try:
            return _ask_path(kind), None
        except Exception:  # noqa: BLE001
            return None, NO_PICKER
    fn, title = DIALOGS[kind]
    script = PICKER.format(fn=fn, title=title)
    try:
        out = subprocess.run([sys.executable, "-c", script], capture_output=True, timeout=300,
                             env={**os.environ, "PYTHONIOENCODING": "utf-8"})
    except subprocess.TimeoutExpired:
        return None, "Tempo esgotado esperando a seleção."
    if out.returncode != 0:
        return None, NO_PICKER
    return out.stdout.decode("utf-8", "replace").strip(), None


EICAR_SHA256 = "275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f"  # arquivo de teste inofensivo


def save_api_key(key):
    """Grava VT_API_KEY no .env, preservando as outras linhas."""
    target = Path(".env")  # load_env lê este primeiro; só o usa se a chave já estiver nele
    if not (target.is_file() and "VT_API_KEY" in target.read_text(encoding="utf-8")):
        target = home_dir() / ".env"
    lines = target.read_text(encoding="utf-8").splitlines() if target.is_file() else []
    lines = [line for line in lines if line.split("=", 1)[0].strip() != "VT_API_KEY"]
    target.write_text("\n".join([*lines, f"VT_API_KEY={key}"]) + "\n", encoding="utf-8")
    os.environ["VT_API_KEY"] = key


class Job:
    """Escaneamento de uma pasta em segundo plano."""

    def __init__(self, db_path, interval=15.5, daily_limit=500, max_age=7):
        self.db_path, self.interval = db_path, interval
        self.daily_limit, self.max_age = daily_limit, max_age
        self.lock, self.stop, self.thread = threading.Lock(), threading.Event(), None
        self.s = {"state": "idle", "done": 0, "total": 0, "current": "", "message": "", "root": ""}

    def set(self, **kw):
        with self.lock:
            self.s.update(kw)

    def snapshot(self):
        with self.lock:
            return dict(self.s)

    def start(self, root, exts, api_key, **opts):
        if self.thread and self.thread.is_alive():
            raise RuntimeError("Já existe um escaneamento em andamento.")
        self.stop.clear()
        self.set(state="listing", done=0, total=0, current="", message="", root=root)
        self.thread = threading.Thread(target=self._run, args=(root, exts, api_key),
                                       kwargs=opts, daemon=True)
        self.thread.start()

    def _run(self, root, exts, api_key, upload=False, upload_max=UPLOAD_MAX,
             signatures_on=False, skip_trusted=False, ignore=()):
        msg = ""
        try:
            db = Database(self.db_path)
            entries = list(iter_files(root, exts, [*DEFAULT_IGNORE, *ignore]))
            ts = time.time()
            db.add_files(root, entries, ts)
            db.prune(root, ts)
            db.requeue(root, include_unknown=upload, include_trusted=not skip_trusted)
            db.skip_oversized(root, UPLOAD_MAX)
            pending = db.pending(root)

            self.set(state="hashing", total=len(pending), message="Calculando hashes")
            for i, item in enumerate(pending):
                if self.stop.is_set():
                    break
                self.set(done=i, current=Path(item["path"]).name)
                if not item["sha256"]:
                    try:
                        db.set_hash(item["path"], sha256_file(item["path"]))
                    except OSError as e:
                        db.finish(item["path"], "error", str(e)[:200])

            if (signatures_on or skip_trusted) and not self.stop.is_set():
                self.set(state="signing", done=0, total=0, current="",
                         message="Verificando assinaturas digitais")
                try:
                    apply_signatures(db, root, skip_trusted, should_stop=self.stop.is_set,
                                     progress=lambda d, t: self.set(done=d, total=t))
                except Exception as e:  # noqa: BLE001 - segue sem assinaturas
                    msg = f"Assinaturas não verificadas ({e}). "

            todo = []
            for item in sorted(db.pending(root), key=priority):
                if usable_cache(db, item["sha256"], self.max_age, upload):
                    db.finish(item["path"], "done")
                else:
                    todo.append(item)

            client = VTClient(api_key, interval=self.interval, on_request=db.bump)
            self.set(state="scanning", done=0, total=len(todo), current="",
                     message="Consultando e enviando" if upload else "Consultando VirusTotal")
            for i, item in enumerate(todo):
                if self.stop.is_set():
                    msg = "Parado pelo usuário."
                    break
                if db.used_today() >= self.daily_limit:
                    msg = "Cota diária atingida. Rode de novo amanhã para continuar."
                    break
                self.set(done=i, current=Path(item["path"]).name)
                try:
                    process_item(item, db, client, upload=upload, max_age_days=self.max_age,
                                 upload_max=upload_max)
                except AuthError as e:
                    msg = str(e)
                    break
                except QuotaExceeded as e:
                    msg = f"{e} Rode de novo mais tarde."
                    break
                except (VTError, requests.RequestException, OSError) as e:
                    db.finish(item["path"], "error", str(e)[:200])
            else:
                self.set(done=len(todo))
            db.save_snapshot(root, build_rows(db.report_rows(root)))
            self.set(state="done", message=(msg + "Concluído.") if msg.endswith(". ") else (msg or "Concluído."), current="")
        except Exception as e:  # noqa: BLE001 - mostra qualquer falha na interface
            self.set(state="error", message=f"Erro: {e}", current="")


class IndicatorJob:
    """Consulta de URLs, domínios e IPs em segundo plano."""

    def __init__(self, db_path, interval=15.5, daily_limit=500):
        self.db_path, self.interval, self.daily_limit = db_path, interval, daily_limit
        self.lock, self.stop, self.thread = threading.Lock(), threading.Event(), None
        self.s = {"state": "idle", "done": 0, "total": 0, "message": "", "rows": []}

    def set(self, **kw):
        with self.lock:
            self.s.update(kw)

    def snapshot(self):
        with self.lock:
            return dict(self.s)

    def start(self, items, api_key, submit_urls=False):
        if self.thread and self.thread.is_alive():
            raise RuntimeError("Já existe uma verificação em andamento.")
        self.stop.clear()
        self.set(state="running", done=0, total=len(items), message="", rows=[])
        self.thread = threading.Thread(target=self._run, args=(items, api_key, submit_urls),
                                       daemon=True)
        self.thread.start()

    def _run(self, items, api_key, submit_urls):
        msg, rows = "", []
        try:
            db = Database(self.db_path)
            client = VTClient(api_key, interval=self.interval, on_request=db.bump)
            for i, text in enumerate(items):
                if self.stop.is_set():
                    msg = "Parado pelo usuário."
                    break
                if db.used_today() >= self.daily_limit:
                    msg = "Cota diária atingida."
                    break
                try:
                    kind, value = classify(text)
                except ValueError as e:
                    rows.append({"alvo": text[:80], "tipo": "?", "veredito": "erro", "deteccoes": "",
                                 "link": "", "extra": {"erro": str(e)}, "engines": []})
                    continue
                try:
                    r = check_indicator(db, client, kind, value, submit_urls)
                    rows.append(indicator_row(kind, value, r))
                except AuthError as e:
                    msg = str(e)
                    break
                except (QuotaExceeded, VTError, requests.RequestException) as e:
                    rows.append({"alvo": value, "tipo": kind, "veredito": "erro", "deteccoes": "",
                                 "link": "", "extra": {"erro": str(e)[:120]}, "engines": []})
                self.set(done=i + 1, rows=list(rows))
            self.set(state="done", rows=list(rows), message=msg or "Concluído.")
        except Exception as e:  # noqa: BLE001
            self.set(state="error", message=f"Erro: {e}")


class Watch:
    """Detecta a aba fechada. Só encerra o servidor se PENTEFINO_EXIT_ON_CLOSE=1 (o hub define isso)."""

    GRACE, STALE = 15, 150  # segundos após o aviso de saída / sem sinal de vida

    def __init__(self):
        self.seen, self.last, self.bye = False, time.time(), None

    def ping(self):
        self.seen, self.last, self.bye = True, time.time(), None

    def leave(self):
        self.bye = time.time()

    def expired(self):
        if not self.seen:
            return False
        now = time.time()
        return (self.bye is not None and now - self.bye > self.GRACE) or now - self.last > self.STALE


BUSY = {"listing", "hashing", "signing", "scanning", "running"}


def make_handler(job, ind_job, db_path, watch=None):
    watch = watch or Watch()
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def _send(self, code, body, ctype="application/json; charset=utf-8"):
            data = body if isinstance(body, bytes) else json.dumps(body, ensure_ascii=False).encode()
            self.send_response(code)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(data)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(data)

        def _guard(self):
            origin = self.headers.get("Origin")
            port = self.server.server_address[1]
            allowed = {f"127.0.0.1:{port}", f"localhost:{port}"}
            if self.headers.get("Host") not in allowed or (
                    origin and origin.split("//", 1)[-1] not in allowed):
                self._send(403, {"error": "acesso negado"})
                return False
            return True

        def do_GET(self):
            if not self._guard():
                return
            route = self.path.split("?")[0]
            if route == "/":
                self._send(200, PAGE.encode("utf-8"), "text/html; charset=utf-8")
            elif route in IMAGES:
                self._send(200, IMAGES[route], "image/webp")
            elif route == "/api/key":
                self._send(200, {"has_key": bool(os.environ.get("VT_API_KEY"))})  # a chave nunca volta à página
            elif route == "/api/ping":
                watch.ping()
                self._send(200, {"ok": True})
            elif route == "/api/status":
                self._send(200, {**job.snapshot(), "used": Database(db_path).used_today(),
                                 "limit": job.daily_limit})
            elif route == "/api/results":
                root = job.snapshot()["root"]
                rows = build_rows(Database(db_path).report_rows(root)) if root else []
                for r in rows:
                    r["engines"] = r.pop("detalhes", {}).get("engines", [])
                self._send(200, rows)
            elif route == "/api/diff":
                root = job.snapshot()["root"]
                d = Database(db_path).diff(root) if root else None
                self._send(200, {"has": True, **d} if d else {"has": False})
            elif route == "/api/ind/status":
                self._send(200, ind_job.snapshot())
            else:
                self._send(404, {"error": "não encontrado"})

        def do_POST(self):
            if not self._guard():
                return
            if "application/json" not in self.headers.get("Content-Type", ""):
                return self._send(415, {"error": "use JSON"})
            try:
                body = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
            except ValueError:
                return self._send(400, {"error": "JSON inválido"})
            key = os.environ.get("VT_API_KEY")

            if self.path == "/api/key":
                new = str(body.get("key", "")).strip()
                if len(new) != 64 or any(c not in "0123456789abcdefABCDEF" for c in new):
                    return self._send(400, {"error": "A chave tem 64 caracteres (letras de a a f e números). Copie de novo."})
                db = Database(db_path)
                try:  # testa a chave com uma consulta (gasta 1 da cota)
                    VTClient(new, interval=0, on_request=db.bump, max_retries=0).get_file(EICAR_SHA256)
                except AuthError:
                    return self._send(400, {"error": "O VirusTotal recusou essa chave."})
                except (VTError, requests.RequestException):
                    return self._send(502, {"error": "Não consegui testar a chave agora. Confira a internet e tente de novo em um minuto."})
                try:
                    save_api_key(new)
                except OSError as e:
                    return self._send(500, {"error": f"Não consegui salvar a chave: {e}"})
                return self._send(200, {"ok": True})

            if self.path == "/api/bye":
                watch.leave()
                return self._send(200, {"ok": True})
            if self.path == "/api/stop":
                job.stop.set()
                return self._send(200, {"ok": True})
            if self.path == "/api/ind/stop":
                ind_job.stop.set()
                return self._send(200, {"ok": True})
            if self.path in ("/api/pick-folder", "/api/pick-file"):
                path, err = pick_path(self.path.rsplit("-", 1)[1])
                return self._send(500, {"error": err}) if err else self._send(200, {"path": path})

            if self.path == "/api/ind/start":
                items = [str(i).strip() for i in body.get("items", []) if str(i).strip()][:50]
                if not items:
                    return self._send(400, {"error": "Digite pelo menos um alvo."})
                if not key:
                    return self._send(400, {"error": "Cadastre sua chave em \"Chave de API\", no topo da página."})
                try:
                    ind_job.start(items, key, bool(body.get("submit_urls")))
                except RuntimeError as e:
                    return self._send(409, {"error": str(e)})
                return self._send(200, {"ok": True})

            if self.path == "/api/details":
                root = job.snapshot()["root"]
                rows = build_rows(Database(db_path).report_rows(root, str(body.get("path", "")))) if root else []
                if not rows:
                    return self._send(404, {"error": "arquivo não encontrado"})
                r = rows[0]
                return self._send(200, {"engines": r["detalhes"].get("engines", []),
                                        "label": r["detalhes"].get("label", ""),
                                        "type": r["detalhes"].get("type", ""),
                                        "assinatura": r["assinatura"], "editora": r["editora"],
                                        "observacao": r["observacao"], "sha256": r["sha256"]})

            root = str(body.get("path", "")).strip().strip('"')
            root = str(Path(root).expanduser().resolve()) if root else ""
            is_file = os.path.isfile(root)
            if not root or not (is_file or os.path.isdir(root)):
                return self._send(400, {"error": "Arquivo ou pasta não encontrado."})
            ignore = [str(i) for i in body.get("ignore", []) if str(i).strip()]

            if self.path == "/api/preview":
                entries = list(iter_files(root, None, [*DEFAULT_IGNORE, *ignore]))
                counts = Counter(Path(p).suffix.lower().lstrip(".") for p, _, _ in entries)
                counts.pop("", None)
                exts = [{"ext": e, "count": c, "risky": e in RISKY_EXTS} for e, c in counts.items()]
                exts.sort(key=lambda x: (not x["risky"], -x["count"]))
                remaining = max(0, job.daily_limit - Database(db_path).used_today())
                return self._send(200, {"total": len(entries), "exts": exts, "remaining": remaining,
                                        "has_key": bool(key), "is_file": is_file,
                                        "oversized": sum(s > UPLOAD_MAX for _, s, _ in entries),
                                        "sig_supported": signatures.is_supported()})

            if self.path == "/api/start":
                exts = [e for e in body.get("exts", []) if isinstance(e, str) and e]
                if is_file:
                    exts = None
                elif not exts:
                    return self._send(400, {"error": "Marque pelo menos um tipo de arquivo."})
                if not key:
                    return self._send(400, {"error": "Cadastre sua chave em \"Chave de API\", no topo da página."})
                upload = bool(body.get("upload"))
                if upload and not body.get("confirm_upload"):
                    return self._send(400, {"error": "Confirme o envio de arquivos."})
                try:
                    mb = float(body.get("upload_max_mb", 32))
                except (TypeError, ValueError):
                    mb = 32
                try:
                    job.start(root, exts, key, upload=upload,
                              upload_max=int(min(max(mb, 1), 650) * 1024 * 1024),
                              signatures_on=bool(body.get("signatures")),
                              skip_trusted=bool(body.get("skip_trusted")), ignore=ignore)
                except RuntimeError as e:
                    return self._send(409, {"error": str(e)})
                return self._send(200, {"ok": True})

            self._send(404, {"error": "não encontrado"})

    return Handler


def serve(port=8765, db_path=None, open_browser=True, start_path=None):
    from .paths import default_db
    load_env()
    db_path = db_path or default_db()
    job, ind_job, watch = Job(db_path), IndicatorJob(db_path), Watch()
    server, last_error = None, None
    # tenta a porta pedida e as 19 seguintes; por fim deixa o sistema escolher uma livre
    for p in [*range(port, port + 20), 0]:
        try:
            server = ThreadingHTTPServer(("127.0.0.1", p), make_handler(job, ind_job, db_path, watch))
            break
        except OSError as e:
            last_error = e
    if server is None:
        raise last_error
    url = f"http://127.0.0.1:{server.server_address[1]}"
    print(f"Pente-fino rodando em {url}  (Ctrl+C ou feche esta janela para encerrar)")
    if open_browser:
        webbrowser.open(url + (f"/?path={quote(start_path)}" if start_path else ""))
    if os.environ.get("PENTEFINO_EXIT_ON_CLOSE") == "1":
        def _guard():
            while True:
                time.sleep(1)
                busy = any(j.snapshot().get("state") in BUSY for j in (job, ind_job))
                if watch.expired() and not busy:  # com escaneamento em andamento, espera terminar
                    print("Aba fechada, encerrando.")
                    server.shutdown()
                    return

        threading.Thread(target=_guard, daemon=True).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        job.stop.set()
        ind_job.stop.set()
        print("\nEncerrado.")
