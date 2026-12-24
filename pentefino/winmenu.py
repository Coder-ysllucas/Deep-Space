"""Menu "Escanear com Pente-fino" ao clicar com o botão direito em pastas (Windows, sem admin)."""
from __future__ import annotations

import sys

SHELL = r"Software\Classes\Directory\shell"
BG = r"Software\Classes\Directory\Background\shell"
KEYS = [rf"{SHELL}\pentefino", rf"{BG}\pentefino"]
LEGACY_KEYS = [rf"{SHELL}\vtfolder", rf"{BG}\vtfolder"]  # nome antigo do projeto


def build_command() -> str:
    exe = sys.executable
    if getattr(sys, "frozen", False):
        return f'"{exe}" web --path "%V"'
    return f'"{exe}" -m pentefino web --path "%V"'


def _delete(keys):
    import winreg
    for key in keys:
        for sub in (key + r"\command", key):
            try:
                winreg.DeleteKey(winreg.HKEY_CURRENT_USER, sub)
            except FileNotFoundError:
                pass


def install():
    import winreg
    _delete(LEGACY_KEYS)  # remove o menu antigo, que apontaria para um módulo que não existe mais
    for key in KEYS:
        with winreg.CreateKey(winreg.HKEY_CURRENT_USER, key) as k:
            winreg.SetValueEx(k, "", 0, winreg.REG_SZ, "Escanear com Pente-fino")
            winreg.SetValueEx(k, "Icon", 0, winreg.REG_SZ, sys.executable)
        with winreg.CreateKey(winreg.HKEY_CURRENT_USER, key + r"\command") as k:
            winreg.SetValueEx(k, "", 0, winreg.REG_SZ, build_command())


def uninstall():
    _delete(KEYS + LEGACY_KEYS)
