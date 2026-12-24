"""URLs, domínios e IPs: classificação e consulta (reaproveita cache e cota do banco)."""
from __future__ import annotations

import hashlib
import ipaddress
import json
import re
import time

from .report import verdict_from_counts

GUI = "https://www.virustotal.com/gui/"


def classify(text):
    t = text.strip()
    try:
        ipaddress.ip_address(t)
        return "ip", t
    except ValueError:
        pass
    if re.match(r"^https?://", t, re.I):
        return "url", t
    if "/" in t or "?" in t:
        return "url", "http://" + t
    if re.match(r"^[A-Za-z0-9-]+(\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}\.?$", t):
        return "domain", t.lower().rstrip(".")
    raise ValueError(f"Não reconheci como URL, domínio ou IP: {t[:60]}")


def vt_link(kind, value):
    if kind == "url":
        return GUI + "url/" + hashlib.sha256(value.encode()).hexdigest()
    return GUI + ("domain/" if kind == "domain" else "ip-address/") + value


def check_indicator(db, client, kind, value, submit_urls=False, max_age_hours=24):
    key = f"{kind}:{value}"
    r = db.get_result(key)
    if r and r["state"] == "found" and time.time() - r["checked_at"] <= max_age_hours * 3600:
        return r
    stats = client.lookup(kind, value)
    if stats is None and kind == "url" and submit_urls:
        stats = client.wait_analysis(client.submit_url(value))
    db.save_result(key, "found" if stats else "unknown", stats)
    return db.get_result(key)


def indicator_row(kind, value, r, threshold=3):
    details = json.loads(r["details"]) if r["details"] else {}
    found = r["state"] == "found"
    return {"alvo": value, "tipo": kind, "link": vt_link(kind, value),
            "veredito": verdict_from_counts(r["state"], r["malicious"], r["suspicious"], threshold),
            "deteccoes": f"{r['malicious'] or 0}/{r['total']}" if found and r["total"] else "",
            "extra": details.get("extra", {}), "engines": details.get("engines", [])}
