"""Lógica de processamento de um arquivo: cache -> hash -> (opcional) upload."""
from __future__ import annotations

import time
from pathlib import Path

from . import signatures
from .client import UPLOAD_MAX
from .scanner import RISKY_EXTS


def usable_cache(db, sha, max_age_days, upload):
    r = db.get_result(sha)
    if not r or time.time() - r["checked_at"] > max_age_days * 86400:
        return None
    if r["state"] == "found":
        return r
    if r["state"] == "unknown" and not upload:
        return r
    return None  # "analyzing" ou "unknown" com upload ligado: tenta de novo


def process_item(item, db, client, *, upload, max_age_days, upload_max=UPLOAD_MAX):
    """Processa um item da fila e devolve o tipo de ação realizada."""
    path, sha = item["path"], item["sha256"]

    if usable_cache(db, sha, max_age_days, upload):
        db.finish(path, "done")
        return "cache"

    # hash já conhecido como "desconhecido" há pouco: com upload, pula a consulta repetida
    r = db.get_result(sha)
    recently_unknown = (upload and r is not None and r["state"] == "unknown"
                        and time.time() - r["checked_at"] <= max_age_days * 86400)
    if not recently_unknown:
        stats = client.get_file(sha)
        if stats is not None:
            db.save_result(sha, "found", stats)
            db.finish(path, "done")
            return "consultado"

    if not upload:
        db.save_result(sha, "unknown")
        db.finish(path, "done")
        return "desconhecido"

    if item["size"] > upload_max:
        db.save_result(sha, "unknown")
        db.finish(path, "skipped", f"maior que {upload_max // (1024 * 1024)} MB: não enviado")
        return "ignorado"

    analysis_id = client.upload_file(Path(path))
    stats = client.wait_analysis(analysis_id)
    if stats:
        db.save_result(sha, "found", stats)
    else:
        db.save_result(sha, "analyzing")
    db.finish(path, "done")
    return "enviado"


def priority(item):
    """Ordem da fila: executáveis primeiro; dentro deles, os sem assinatura válida."""
    ext = Path(item["path"]).suffix.lower().lstrip(".")
    return (ext not in RISKY_EXTS, item["sig_status"] == "Valid", item["path"])


def apply_signatures(db, root, skip_trusted, progress=None, should_stop=lambda: False):
    """Verifica assinaturas (só Windows) e, se pedido, dispensa arquivos de editoras confiáveis."""
    if not signatures.is_supported():
        return
    todo = [p for p in db.unsigned_candidates(root) if signatures.needs_check(p)]
    for start in range(0, len(todo), 40):
        if should_stop():
            return
        chunk = todo[start:start + 40]
        found = signatures.check_signatures(chunk)
        for p in chunk:
            r = found.get(p, {"status": "UnknownError", "signer": ""})
            db.set_signature(p, r["status"], r["signer"])
        if progress:
            progress(min(start + 40, len(todo)), len(todo))
    if skip_trusted:
        trusted = signatures.trusted_publishers()
        for item in db.pending(root):
            if item["sig_status"] == "Valid" and signatures.is_trusted(item["sig_signer"], trusted):
                db.finish(item["path"], "trusted", item["sig_signer"])
