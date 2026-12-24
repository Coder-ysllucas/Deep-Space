"""Cliente mínimo da API v3 do VirusTotal com controle de taxa."""
from __future__ import annotations

import base64
import time
from pathlib import Path

import requests

BASE = "https://www.virustotal.com/api/v3"
DIRECT_UPLOAD_MAX = 32 * 1024 * 1024  # acima disso, precisa de URL pré-assinada
UPLOAD_MAX = 650 * 1024 * 1024


class VTError(Exception):
    pass


class AuthError(VTError):
    pass


class QuotaExceeded(VTError):
    pass


def extract_details(attrs: dict) -> dict:
    """Engines que detectaram (com o nome da ameaça) e metadados úteis."""
    results = attrs.get("last_analysis_results") or attrs.get("results") or {}
    engines = [{"e": n, "c": v.get("category"), "r": v.get("result")}
               for n, v in results.items() if v.get("category") in ("malicious", "suspicious")]
    engines.sort(key=lambda x: (x["c"] != "malicious", x["e"].lower()))
    d = {"engines": engines}
    label = (attrs.get("popular_threat_classification") or {}).get("suggested_threat_label")
    if label:
        d["label"] = label
    if attrs.get("type_description"):
        d["type"] = attrs["type_description"]
    return d


def summarize(stats: dict, attrs: dict = None) -> dict:
    m, s = stats.get("malicious", 0), stats.get("suspicious", 0)
    h, u = stats.get("harmless", 0), stats.get("undetected", 0)
    out = {"malicious": m, "suspicious": s, "harmless": h, "undetected": u, "total": m + s + h + u}
    if attrs is not None:
        out["details"] = extract_details(attrs)
    return out


class VTClient:
    def __init__(self, api_key, interval=15.5, on_request=None, max_retries=3):
        self.session = requests.Session()
        self.session.headers["x-apikey"] = api_key
        self.interval = interval          # segundos mínimos entre requisições
        self.on_request = on_request      # chamado a cada requisição (contador de cota)
        self.max_retries = max_retries
        self._last = 0.0

    def _wait(self):
        delta = time.monotonic() - self._last
        if delta < self.interval:
            time.sleep(self.interval - delta)

    def _request(self, method, url, **kwargs):
        for attempt in range(self.max_retries + 1):
            self._wait()
            self._last = time.monotonic()
            if self.on_request:
                self.on_request()
            resp = self.session.request(method, url, timeout=120, **kwargs)
            if resp.status_code == 429:
                if attempt == self.max_retries:
                    break
                retry = resp.headers.get("Retry-After", "")
                time.sleep(int(retry) if retry.isdigit() else 60 * 2 ** attempt)
                continue
            if resp.status_code in (401, 403):
                raise AuthError("Chave de API inválida ou sem permissão.")
            return resp
        raise QuotaExceeded("Limite de requisições do VirusTotal atingido.")

    @staticmethod
    def _check(resp):
        if not resp.ok:
            try:
                msg = resp.json()["error"]["message"]
            except Exception:
                msg = resp.text[:120]
            raise VTError(f"HTTP {resp.status_code}: {msg}")

    def _get_object(self, path):
        resp = self._request("GET", f"{BASE}/{path}")
        if resp.status_code == 404:
            return None
        self._check(resp)
        return resp.json()["data"]["attributes"]

    def get_file(self, sha256):
        """Resumo do arquivo se o VT já o conhece; None se não conhece."""
        attrs = self._get_object(f"files/{sha256}")
        stats = attrs.get("last_analysis_stats") if attrs else None
        return summarize(stats, attrs) if stats else None

    def lookup(self, kind, value):
        """Consulta uma URL, um domínio ou um IP. None se o VT não conhece."""
        if kind == "url":
            ident = base64.urlsafe_b64encode(value.encode()).decode().rstrip("=")
            path = f"urls/{ident}"
        else:
            path = f"{'domains' if kind == 'domain' else 'ip_addresses'}/{value}"
        attrs = self._get_object(path)
        stats = attrs.get("last_analysis_stats") if attrs else None
        if not stats:
            return None
        out = summarize(stats, attrs)
        extra = {k: attrs[k] for k in ("country", "as_owner", "registrar", "reputation", "title")
                 if attrs.get(k) not in (None, "")}
        if extra:
            out["details"]["extra"] = extra
        return out

    def submit_url(self, url) -> str:
        resp = self._request("POST", f"{BASE}/urls", data={"url": url})
        self._check(resp)
        return resp.json()["data"]["id"]

    def upload_file(self, path: Path) -> str:
        """Envia o arquivo e devolve o id da análise."""
        path = Path(path)
        url = f"{BASE}/files"
        if path.stat().st_size > DIRECT_UPLOAD_MAX:
            resp = self._request("GET", f"{BASE}/files/upload_url")
            self._check(resp)
            url = resp.json()["data"]
        with open(path, "rb") as fh:
            resp = self._request("POST", url, files={"file": (path.name, fh)})
        self._check(resp)
        return resp.json()["data"]["id"]

    def wait_analysis(self, analysis_id, max_polls=12):
        """Consulta a análise até concluir. None se não terminou a tempo."""
        for _ in range(max_polls):
            resp = self._request("GET", f"{BASE}/analyses/{analysis_id}")
            self._check(resp)
            attrs = resp.json()["data"]["attributes"]
            if attrs.get("status") == "completed":
                return summarize(attrs.get("stats", {}), attrs)
        return None
