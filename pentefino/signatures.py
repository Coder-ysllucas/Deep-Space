"""Verificação local de assinatura digital (Authenticode) no Windows. Não usa a API."""
from __future__ import annotations

import json
import os
import re
import subprocess
import tempfile
from pathlib import Path

from .paths import home_dir

SIGN_EXTS = {".exe", ".dll", ".sys", ".scr", ".msi", ".ocx", ".cpl", ".drv"}
STATUS_PT = {"Valid": "válida", "NotSigned": "sem assinatura", "HashMismatch": "ADULTERADA",
             "NotTrusted": "não confiável", "UnknownError": "erro", "Incompatible": "incompatível",
             "NotSupportedFileFormat": "formato sem suporte"}
DEFAULT_TRUSTED = [
    "Microsoft Corporation", "Microsoft Windows", "Microsoft Windows Publisher", "Valve", "Valve Corp.",
    "Google LLC", "NVIDIA Corporation", "Intel Corporation", "Advanced Micro Devices, Inc.",
    "Adobe Inc.", "Mozilla Corporation", "Apple Inc.", "Epic Games, Inc.", "Unity Technologies ApS",
    "Oracle America, Inc.", "Realtek Semiconductor Corp.", "Logitech Inc", "Discord Inc.",
]
PS = r"""
[Console]::OutputEncoding = [Text.Encoding]::UTF8
$ErrorActionPreference = "SilentlyContinue"
$out = foreach ($p in (Get-Content -LiteralPath $env:VTF_LIST -Encoding UTF8)) {
  $s = Get-AuthenticodeSignature -LiteralPath $p
  [pscustomobject]@{ path = [string]$p; status = [string]$s.Status;
    signer = $(if ($s.SignerCertificate) { $s.SignerCertificate.Subject } else { "" }) }
}
ConvertTo-Json -InputObject @($out) -Compress
"""


def is_supported() -> bool:
    return os.name == "nt"


def needs_check(path) -> bool:
    return Path(path).suffix.lower() in SIGN_EXTS


def common_name(subject: str) -> str:
    m = re.search(r'CN=(?:"((?:[^"]|"")*)"|([^,]+))', subject or "")
    if not m:
        return ""
    return m.group(1).replace('""', '"') if m.group(1) is not None else m.group(2).strip()


def trusted_publishers():
    names = list(DEFAULT_TRUSTED)
    extra = home_dir() / "trusted_publishers.txt"  # um nome (CN) por linha
    if extra.is_file():
        names += [l.strip() for l in extra.read_text(encoding="utf-8").splitlines()
                  if l.strip() and not l.startswith("#")]
    return names


def is_trusted(signer, trusted) -> bool:
    return bool(signer) and signer.lower() in {t.lower() for t in trusted}


def check_signatures(paths, batch=40):
    """Devolve {caminho: {"status": ..., "signer": CN}} (vários arquivos por chamada)."""
    out = {}
    for i in range(0, len(paths), batch):
        chunk = paths[i:i + batch]
        with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False, encoding="utf-8") as f:
            f.write("\n".join(chunk))
        try:
            proc = subprocess.run(
                ["powershell", "-NoProfile", "-NonInteractive", "-ExecutionPolicy", "Bypass",
                 "-Command", PS],
                capture_output=True, timeout=60 + 5 * len(chunk),
                env={**os.environ, "VTF_LIST": f.name})
            text = proc.stdout.decode("utf-8", "replace")
            data = json.loads(text[text.index("["):]) if "[" in text else []
        except (OSError, subprocess.SubprocessError, ValueError):
            data = []
        finally:
            os.unlink(f.name)
        for d in data:
            path = d.get("path")
            if isinstance(path, dict):  # PowerShell 5 serializa strings do Get-Content como objeto
                path = path.get("value")
            if isinstance(path, str):
                out[path] = {"status": str(d.get("status") or "UnknownError"),
                             "signer": common_name(str(d.get("signer") or ""))}
    return out
