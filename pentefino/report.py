"""Geração de relatórios (HTML, CSV, JSON) a partir do banco."""
from __future__ import annotations

import csv
import html
import json
from collections import Counter
from pathlib import Path

from .signatures import STATUS_PT

VT_LINK = "https://www.virustotal.com/gui/file/"
ORDER = {"malicioso": 0, "suspeito": 1, "erro": 2, "desconhecido": 3, "em análise": 3,
         "pendente": 4, "limpo": 5, "assinado": 5, "ignorado": 6}
CSS_CLASS = {"malicioso": "bad", "suspeito": "warn", "limpo": "ok", "assinado": "ok"}
FIELDS = ["veredito", "deteccoes", "arquivo", "tamanho", "assinatura", "editora", "ameaca",
          "sha256", "link", "observacao"]


def verdict_from_counts(state, malicious, suspicious, threshold=3) -> str:
    if state == "unknown":
        return "desconhecido"
    if state == "analyzing":
        return "em análise"
    if state == "found":
        m, s = malicious or 0, suspicious or 0
        if m >= threshold:
            return "malicioso"
        return "suspeito" if (m or s) else "limpo"
    return "pendente"


def verdict(row, threshold=3) -> str:
    q = row["qstate"]
    if q == "skipped":
        return "ignorado"
    if q == "error":
        return "erro"
    if q == "trusted":
        return "assinado"
    if q == "pending":
        return "pendente"
    v = verdict_from_counts(row["rstate"], row["malicious"], row["suspicious"], threshold)
    if row["sig_status"] == "HashMismatch" and v in ("limpo", "desconhecido", "em análise", "pendente"):
        return "suspeito"  # assinatura digital quebrada = arquivo alterado depois de assinado
    return v


def build_rows(db_rows, threshold=3):
    out = []
    for r in db_rows:
        sha = r["sha256"] or ""
        found = r["rstate"] == "found" and r["total"]
        details = json.loads(r["details"]) if r["details"] else {}
        notes = [r["note"]] if r["note"] else []
        if r["sig_status"] == "HashMismatch":
            notes.append("assinatura digital adulterada (o arquivo mudou depois de assinado)")
        out.append({
            "veredito": verdict(r, threshold),
            "deteccoes": f"{r['malicious'] or 0}/{r['total']}" if found else "",
            "arquivo": r["path"],
            "tamanho": r["size"],
            "assinatura": STATUS_PT.get(r["sig_status"], r["sig_status"] or ""),
            "editora": r["sig_signer"] or "",
            "ameaca": details.get("label", ""),
            "sha256": sha,
            "link": VT_LINK + sha if sha else "",
            "observacao": "; ".join(notes),
            "_m": r["malicious"] or 0,
            "_s": r["suspicious"] or 0,
            "detalhes": details,
        })
    out.sort(key=lambda x: (ORDER.get(x["veredito"], 9), -x["_m"], -x["_s"], x["arquivo"]))
    return out


def summarize(rows) -> dict:
    return dict(Counter(r["veredito"] for r in rows))


def human_size(n) -> str:
    n = float(n or 0)
    for unit in ("B", "KB", "MB", "GB"):
        if n < 1024 or unit == "GB":
            return f"{n:.0f} {unit}" if unit == "B" else f"{n:.1f} {unit}"
        n /= 1024


def write_report(rows, output):
    output = Path(output)
    ext = output.suffix.lower()
    clean = [{k: r[k] for k in FIELDS} for r in rows]
    if ext == ".csv":
        with open(output, "w", newline="", encoding="utf-8-sig") as f:
            w = csv.DictWriter(f, fieldnames=FIELDS)
            w.writeheader()
            w.writerows(clean)
    elif ext == ".json":
        for c, r in zip(clean, rows):
            c["engines"] = r["detalhes"].get("engines", [])
        output.write_text(json.dumps(clean, ensure_ascii=False, indent=2), encoding="utf-8")
    else:
        output.write_text(_html(rows), encoding="utf-8")


def _engines_html(r) -> str:
    engines = r["detalhes"].get("engines", [])
    if not engines:
        return ""
    items = "".join(f"<li>{html.escape(e['e'])}: {html.escape(str(e['r'] or e['c']))}</li>"
                    for e in engines)
    return f"<details><summary>{len(engines)} engines detectaram</summary><ul>{items}</ul></details>"


def _html(rows) -> str:
    counts = summarize(rows)
    chips = "".join(
        f'<span class="chip {CSS_CLASS.get(k, "unk")}">{html.escape(k)}: {v}</span>'
        for k, v in sorted(counts.items(), key=lambda kv: ORDER.get(kv[0], 9)))
    body = []
    for r in rows:
        cls = CSS_CLASS.get(r["veredito"], "unk")
        sha = r["sha256"]
        link = (f'<a href="{html.escape(r["link"])}" target="_blank" rel="noopener">'
                f'{html.escape(sha[:12])}…</a>') if sha else ""
        extra = ""
        if r["ameaca"]:
            extra += f"<br><small>ameaça: {html.escape(r['ameaca'])}</small>"
        if r["observacao"]:
            extra += f"<br><small>{html.escape(r['observacao'])}</small>"
        sig = html.escape(r["assinatura"]) + (
            f"<br><small>{html.escape(r['editora'])}</small>" if r["editora"] else "")
        body.append(
            f'<tr><td><span class="chip {cls}">{html.escape(r["veredito"])}</span></td>'
            f'<td>{html.escape(r["deteccoes"])}</td>'
            f'<td class="path">{html.escape(r["arquivo"])}{extra}{_engines_html(r)}</td>'
            f'<td>{human_size(r["tamanho"])}</td><td>{sig}</td><td>{link}</td></tr>')
    return (TEMPLATE.replace("{{CHIPS}}", chips)
            .replace("{{ROWS}}", "\n".join(body))
            .replace("{{TOTAL}}", str(len(rows))))


TEMPLATE = """<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Relatório Pente-fino</title>
<style>
:root{--bg:#fff;--fg:#1a1a1a;--mut:#666;--line:#e2e2e2;--bad:#c62828;--warn:#b26a00;--ok:#2e7d32;--unk:#555}
@media (prefers-color-scheme:dark){:root{--bg:#161616;--fg:#eee;--mut:#999;--line:#333;--bad:#ef5350;--warn:#ffb74d;--ok:#66bb6a;--unk:#aaa}}
body{font:14px/1.5 system-ui,sans-serif;background:var(--bg);color:var(--fg);margin:0;padding:24px}
h1{font-size:20px;margin:0 0 4px}.sub{color:var(--mut);margin-bottom:16px}
.chip{display:inline-block;padding:1px 9px;border-radius:99px;border:1px solid currentColor;font-size:12px;margin:0 6px 6px 0}
.bad{color:var(--bad)}.warn{color:var(--warn)}.ok{color:var(--ok)}.unk{color:var(--unk)}
.wrap{overflow-x:auto}table{border-collapse:collapse;width:100%}
th,td{text-align:left;padding:7px 10px;border-bottom:1px solid var(--line);vertical-align:top}
th{color:var(--mut);font-weight:600}.path{word-break:break-all}small{color:var(--mut)}
a{color:inherit}ul{margin:4px 0;padding-left:18px}
</style></head><body>
<h1>Relatório Pente-fino</h1>
<div class="sub">{{TOTAL}} arquivos analisados</div>
<div>{{CHIPS}}</div>
<div class="wrap"><table>
<thead><tr><th>Veredito</th><th>Detecções</th><th>Arquivo</th><th>Tamanho</th><th>Assinatura</th><th>SHA-256</th></tr></thead>
<tbody>
{{ROWS}}
</tbody></table></div>
</body></html>
"""
