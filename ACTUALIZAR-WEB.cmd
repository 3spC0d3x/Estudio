@echo off
cd /d "%~dp0"
python "_web\generar.py"
start "" "ESTUDIO.html"
