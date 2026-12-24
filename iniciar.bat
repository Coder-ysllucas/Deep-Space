@echo off
cd /d "%~dp0"
title Pente-fino

if not exist ".venv\Scripts\python.exe" (
    echo Primeira execucao: criando o ambiente, aguarde...
    python --version >nul 2>&1
    if errorlevel 1 (
        echo Python nao encontrado. Instale em https://www.python.org e marque Add to PATH.
        pause
        exit /b 1
    )
    python -m venv .venv
)

".venv\Scripts\python.exe" -m pip show pentefino >nul 2>&1
if errorlevel 1 (
    echo Instalando o Pente-fino, aguarde...
    ".venv\Scripts\python.exe" -m pip uninstall -y vtfolder >nul 2>&1
    ".venv\Scripts\python.exe" -m pip install -e .
)

echo Iniciando o Pente-fino. Feche esta janela para encerrar.
".venv\Scripts\python.exe" -m pentefino web
echo.
echo O Pente-fino foi encerrado.
pause
