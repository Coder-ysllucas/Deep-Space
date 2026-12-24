"""Interface de linha de comando do Pente-fino."""
from __future__ import annotations

import argparse
import os
import sys
import time
from datetime import datetime
from pathlib import Path

import requests
from rich.console import Console
from rich.progress import (BarColumn, Progress, SpinnerColumn, TaskProgressColumn,
                           TextColumn, TimeRemainingColumn)
from rich.table import Table

from . import signatures
from .client import UPLOAD_MAX, AuthError, QuotaExceeded, VTClient, VTError
from .db import Database
from .engine import apply_signatures, priority, process_item, usable_cache
from .indicators import check_indicator, classify, indicator_row
from .paths import default_db
from .report import build_rows, summarize, write_report
from .scanner import DEFAULT_IGNORE, iter_files, load_env, sha256_file

console = Console()


def _progress():
    return Progress(SpinnerColumn(), TextColumn("{task.description}"), BarColumn(),
                    TaskProgressColumn(), TimeRemainingColumn(), console=console)


def _root(path) -> str:
    return str(Path(path).expanduser().resolve())


def print_diff(d, limit=10):
    when = datetime.fromtimestamp(d["previous"]).strftime("%d/%m/%Y %H:%M")
    console.print(f"\n[bold]Mudanças desde a varredura de {when}[/]")
    sections = [("Novos", d["new"]), ("Alterados", d["changed"]), ("Removidos", d["removed"]),
                ("Com mais detecções que antes",
                 [f"{w['path']} ({w['before']} → {w['after']})" for w in d["worse"]])]
    shown = False
    for title, items in sections:
        if items:
            shown = True
            console.print(f"  {title}: {len(items)}")
            for p in items[:limit]:
                console.print(f"    [dim]{p}[/]", highlight=False)
            if len(items) > limit:
                console.print(f"    [dim]... e mais {len(items) - limit}[/]")
    if not shown:
        console.print("  Nenhuma mudança.")


def write_github_summary(summary, rows):
    path = os.environ.get("GITHUB_STEP_SUMMARY")
    if not path:
        return
    lines = ["## Pente-fino", "", "| Veredito | Qtde |", "|---|---|"]
    lines += [f"| {k} | {v} |" for k, v in summary.items()]
    flagged = [r for r in rows if r["veredito"] in ("malicioso", "suspeito")][:20]
    if flagged:
        lines += ["", "| Veredito | Detecções | Arquivo |", "|---|---|---|"]
        lines += [f"| {r['veredito']} | {r['deteccoes']} | `{r['arquivo'].replace('|', '/')}` |"
                  for r in flagged]
    with open(path, "a", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


def run_scan(args) -> int:
    load_env()
    root = _root(args.path)
    if not os.path.exists(root):
        console.print(f"[red]Arquivo ou pasta não encontrado:[/] {root}")
        return 2
    api_key = os.environ.get("VT_API_KEY", "")
    if not api_key and not args.dry_run:
        console.print("[red]Defina VT_API_KEY no ambiente ou em um arquivo .env[/]")
        return 2

    db = Database(args.db or default_db())
    ignore = DEFAULT_IGNORE + (args.ignore or [])
    max_size = int(args.max_size * 1024 * 1024) if args.max_size else None
    with console.status("Listando arquivos..."):
        entries = list(iter_files(root, args.ext, ignore, max_size))

    run_ts = time.time()
    db.add_files(root, entries, run_ts)
    db.prune(root, run_ts)
    if args.rescan:
        db.reset_root(root)
    db.requeue(root, include_unknown=args.upload, include_trusted=not args.skip_trusted)
    db.skip_oversized(root, UPLOAD_MAX)
    pending = db.pending(root)
    console.print(f"{len(entries)} arquivos encontrados, {len(pending)} na fila.")

    # Fase 1: hash local (não gasta cota)
    with _progress() as prog:
        task = prog.add_task("Calculando hashes", total=len(pending))
        for item in pending:
            if not item["sha256"]:
                try:
                    db.set_hash(item["path"], sha256_file(item["path"]))
                except OSError as e:
                    db.finish(item["path"], "error", str(e)[:200])
            prog.advance(task)

    # Fase 1b: assinatura digital (só Windows, também sem cota)
    if args.signatures or args.skip_trusted:
        if not signatures.is_supported():
            console.print("[yellow]Verificação de assinatura só funciona no Windows; ignorando.[/]")
        else:
            with _progress() as prog:
                task = prog.add_task("Verificando assinaturas", total=None)
                try:
                    apply_signatures(db, root, args.skip_trusted,
                                     progress=lambda d, t: prog.update(task, total=t, completed=d))
                except Exception as e:  # noqa: BLE001
                    console.print(f"[yellow]Não consegui verificar as assinaturas ({e}); seguindo sem elas.[/]")

    # Fase 2: separa o que já está em cache do que precisa consultar
    todo, from_cache = [], 0
    for item in sorted(db.pending(root), key=priority):
        if usable_cache(db, item["sha256"], args.max_age, args.upload):
            from_cache += 1
            if not args.dry_run:
                db.finish(item["path"], "done")
        else:
            todo.append(item)
    unique = len({i["sha256"] for i in todo})
    remaining = max(0, args.daily_limit - db.used_today())
    console.print(f"Já em cache: {from_cache} | consultas necessárias: {unique}")
    console.print(f"Tempo estimado: ~{unique * args.interval / 60:.0f} min | "
                  f"cota restante hoje: {remaining}/{args.daily_limit}")
    if args.upload:
        console.print("[dim]Com --upload, cada envio gasta várias requisições (envio + consultas).[/]")
    if unique > remaining:
        console.print("[yellow]A cota de hoje não cobre tudo: o restante fica pendente. "
                      "Rode o mesmo comando amanhã para continuar.[/]")
    if args.dry_run:
        return 0

    if args.upload and not args.yes:
        console.print("[yellow]Atenção:[/] arquivos desconhecidos pelo VirusTotal serão ENVIADOS "
                      "e ficarão acessíveis a terceiros na plataforma.")
        if input("Continuar? [s/N] ").strip().lower() not in ("s", "sim", "y", "yes"):
            return 0

    # Fase 3: consulta (e upload opcional)
    client = VTClient(api_key, interval=args.interval, on_request=db.bump)
    stop_reason = None
    try:
        with _progress() as prog:
            task = prog.add_task("Consultando VirusTotal", total=len(todo))
            for item in todo:
                if db.used_today() >= args.daily_limit:
                    stop_reason = "cota diária atingida"
                    break
                prog.update(task, description=Path(item["path"]).name[:40])
                try:
                    process_item(item, db, client, upload=args.upload, max_age_days=args.max_age)
                except (AuthError, QuotaExceeded):
                    raise
                except (VTError, requests.RequestException, OSError) as e:
                    db.finish(item["path"], "error", str(e)[:200])
                prog.advance(task)
    except AuthError as e:
        console.print(f"[red]{e}[/]")
        return 2
    except QuotaExceeded as e:
        stop_reason = str(e)
    except KeyboardInterrupt:
        stop_reason = "interrompido pelo usuário"

    rows = build_rows(db.report_rows(root), args.threshold)
    write_report(rows, args.output)
    db.save_snapshot(root, rows)
    summary = summarize(rows)
    console.print("\n[bold]Resumo:[/] " + ", ".join(f"{k}: {v}" for k, v in summary.items()))
    console.print(f"Relatório salvo em [bold]{args.output}[/]")
    d = db.diff(root)
    if d:
        print_diff(d)
    write_github_summary(summary, rows)
    if stop_reason:
        console.print(f"[yellow]Parou: {stop_reason}. Rode o mesmo comando para continuar.[/]")
    return 1 if (args.fail_on_malicious and summary.get("malicioso")) else 0


def run_report(args) -> int:
    root = _root(args.path)
    rows = build_rows(Database(args.db or default_db()).report_rows(root), args.threshold)
    if not rows:
        console.print("[yellow]Nada no banco para essa pasta. Rode `pentefino scan` primeiro.[/]")
        return 1
    write_report(rows, args.output)
    console.print(f"Relatório salvo em [bold]{args.output}[/]")
    return 0


def run_diff(args) -> int:
    d = Database(args.db or default_db()).diff(_root(args.path))
    if not d:
        console.print("[yellow]É preciso ter pelo menos duas varreduras dessa pasta para comparar.[/]")
        return 1
    print_diff(d, limit=50)
    return 0


def run_check(args) -> int:
    load_env()
    api_key = os.environ.get("VT_API_KEY", "")
    if not api_key:
        console.print("[red]Defina VT_API_KEY no ambiente ou em um arquivo .env[/]")
        return 2
    db = Database(args.db or default_db())
    client = VTClient(api_key, interval=args.interval, on_request=db.bump)
    table = Table("Veredito", "Detecções", "Tipo", "Alvo", "Extra")
    colors = {"malicioso": "red", "suspeito": "yellow", "limpo": "green"}
    code = 0
    for text in args.targets:
        try:
            kind, value = classify(text)
            row = indicator_row(kind, value, check_indicator(db, client, kind, value, args.submit))
        except ValueError as e:
            console.print(f"[red]{e}[/]")
            continue
        except AuthError as e:
            console.print(f"[red]{e}[/]")
            return 2
        except (QuotaExceeded, VTError, requests.RequestException) as e:
            console.print(f"[red]{value}: {e}[/]")
            break
        v = row["veredito"]
        if v == "malicioso":
            code = 1
        table.add_row(f"[{colors.get(v, 'white')}]{v}[/]", row["deteccoes"], kind, value,
                      ", ".join(f"{k}: {x}" for k, x in row["extra"].items()))
    console.print(table)
    return code


def run_menu(args) -> int:
    if os.name != "nt":
        console.print("[red]O menu do botão direito só existe no Windows.[/]")
        return 2
    from . import winmenu
    if args.action == "install":
        winmenu.install()
        console.print("Pronto! Clique com o botão direito em uma pasta e escolha "
                      "[bold]Escanear com Pente-fino[/] (no Windows 11: Mostrar mais opções).")
    else:
        winmenu.uninstall()
        console.print("Menu removido.")
    return 0


def run_web(args) -> int:
    from .webapp import serve
    start = args.path.rstrip('"') if args.path else None
    if start and start.endswith(":"):  # "C:\" chega como C:" ao passar pelas aspas
        start += "\\"
    serve(args.port, args.db or default_db(), open_browser=not args.no_browser, start_path=start)
    return 0


def build_parser():
    p = argparse.ArgumentParser(prog="pentefino",
                                description="Escaneie pastas inteiras no VirusTotal.")
    sub = p.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("scan", help="varre um arquivo ou pasta e consulta o VirusTotal")
    s.add_argument("path")
    s.add_argument("--upload", action="store_true",
                   help="envia arquivos desconhecidos (padrão: só consulta por hash)")
    s.add_argument("-y", "--yes", action="store_true", help="não pedir confirmação do upload")
    s.add_argument("--dry-run", action="store_true", help="só estima tempo e cota")
    s.add_argument("--rescan", action="store_true", help="ignora o progresso salvo da pasta")
    s.add_argument("--signatures", action="store_true",
                   help="verifica a assinatura digital dos executáveis (Windows)")
    s.add_argument("--skip-trusted", action="store_true",
                   help="não consulta arquivos com assinatura válida de editoras conhecidas")
    s.add_argument("--ext", nargs="+", help="só estas extensões (ex.: exe dll zip)")
    s.add_argument("--ignore", nargs="+", help="padrões extras a ignorar (ex.: '*.log')")
    s.add_argument("--max-size", type=float, help="ignora arquivos maiores que N MB")
    s.add_argument("--max-age", type=int, default=7, help="validade do cache em dias (7)")
    s.add_argument("--daily-limit", type=int, default=500, help="requisições por dia (500)")
    s.add_argument("--interval", type=float, default=15.5, help="segundos entre requisições")
    s.add_argument("--threshold", type=int, default=3,
                   help="detecções para considerar 'malicioso' (3)")
    s.add_argument("--fail-on-malicious", action="store_true",
                   help="sai com código 1 se houver malicioso (útil em CI)")
    s.add_argument("--db", default=None)
    s.add_argument("-o", "--output", default="relatorio.html",
                   help="relatório (.html, .csv ou .json)")
    s.set_defaults(func=run_scan)

    r = sub.add_parser("report", help="regera o relatório a partir do banco")
    r.add_argument("path")
    r.add_argument("--db", default=None)
    r.add_argument("--threshold", type=int, default=3)
    r.add_argument("-o", "--output", default="relatorio.html")
    r.set_defaults(func=run_report)

    d = sub.add_parser("diff", help="mostra o que mudou desde a varredura anterior da pasta")
    d.add_argument("path")
    d.add_argument("--db", default=None)
    d.set_defaults(func=run_diff)

    c = sub.add_parser("check", help="consulta URLs, domínios ou IPs")
    c.add_argument("targets", nargs="+", metavar="alvo")
    c.add_argument("--submit", action="store_true", help="envia URLs desconhecidas para análise")
    c.add_argument("--interval", type=float, default=15.5)
    c.add_argument("--db", default=None)
    c.set_defaults(func=run_check)

    m = sub.add_parser("context-menu", help="instala/remove o menu do botão direito (Windows)")
    m.add_argument("action", choices=["install", "uninstall"])
    m.set_defaults(func=run_menu)

    w = sub.add_parser("web", help="abre a interface web local")
    w.add_argument("--port", type=int, default=8765)
    w.add_argument("--db", default=None)
    w.add_argument("--path", help="pasta que já abre selecionada")
    w.add_argument("--no-browser", action="store_true")
    w.set_defaults(func=run_web)
    return p


def main():
    args = build_parser().parse_args()
    sys.exit(args.func(args))
