"""Varredura de pastas, hash local e leitura do .env."""
from __future__ import annotations

import fnmatch
import hashlib
import os
import stat
from pathlib import Path

from .paths import home_dir

RISKY_EXTS = {"exe", "dll", "sys", "scr", "msi", "bat", "cmd", "ps1", "vbs", "jar"}
DEFAULT_IGNORE = [".git", "node_modules", "__pycache__", ".venv", ".DS_Store"]


def _ignored(name: str, patterns) -> bool:
    return any(fnmatch.fnmatch(name, p) for p in patterns)


def iter_files(root, exts=None, ignore=(), max_size=None):
    """Gera (caminho, tamanho, mtime) de cada arquivo regular sob `root`.

    Se `root` for um arquivo, gera só ele: foi escolhido à mão, então os
    filtros de extensão e de nomes ignorados não se aplicam.
    """
    if os.path.isfile(root):
        st = os.stat(root)
        if not max_size or st.st_size <= max_size:
            yield str(root), st.st_size, st.st_mtime
        return
    if exts:
        exts = {e.lower() if e.startswith(".") else "." + e.lower() for e in exts}
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if not _ignored(d, ignore)]
        for name in filenames:
            if _ignored(name, ignore):
                continue
            p = Path(dirpath) / name
            if p.is_symlink():
                continue
            if exts and p.suffix.lower() not in exts:
                continue
            try:
                st = p.stat()
            except OSError:
                continue
            if not stat.S_ISREG(st.st_mode):
                continue
            if max_size and st.st_size > max_size:
                continue
            yield str(p), st.st_size, st.st_mtime


def sha256_file(path, chunk=1024 * 1024) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(chunk), b""):
            h.update(block)
    return h.hexdigest()


def load_env(path=None):
    """Carrega um .env simples (da pasta atual ou da pasta do Pente-fino), sem sobrescrever o ambiente."""
    for p in [Path(path)] if path else [Path(".env"), home_dir() / ".env"]:
        if not p.is_file():
            continue
        for line in p.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            os.environ.setdefault(key.strip(), value.strip().strip("\"'"))
