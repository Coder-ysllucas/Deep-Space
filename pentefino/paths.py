"""Onde ficam o .env e o banco de dados."""
from __future__ import annotations

import os
import sys
from pathlib import Path


def home_dir() -> Path:
    env = os.environ.get("PENTEFINO_HOME") or os.environ.get("VTFOLDER_HOME")  # o 2º é o nome antigo
    if env:
        p = Path(env)
    elif getattr(sys, "frozen", False):  # executável gerado com PyInstaller
        p = Path(os.environ.get("APPDATA") or Path.home() / ".config") / "pentefino"
    else:
        root = Path(__file__).resolve().parent.parent
        p = root if (root / "pyproject.toml").exists() else Path.cwd()
    p.mkdir(parents=True, exist_ok=True)
    return p


def default_db() -> str:
    home = home_dir()
    new, old = home / "pentefino.db", home / "vtfolder.db"
    if old.exists() and not new.exists():
        try:
            old.rename(new)  # mantém o histórico de quem já usava o nome antigo
        except OSError:
            return str(old)
    return str(new)
