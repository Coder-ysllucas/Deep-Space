@echo off
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
    echo Rode primeiro o iniciar.bat para criar o ambiente.
    pause
    exit /b 1
)
".venv\Scripts\python.exe" -m pip install pyinstaller
".venv\Scripts\python.exe" -m PyInstaller --onefile --name pentefino --console --collect-submodules rich run_pentefino.py
echo.
echo Pronto: dist\pentefino.exe
pause
