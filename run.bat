@echo off
title Máy chủ Thời khóa biểu TKB
cd /d "%~dp0"
echo ==================================================
echo   Dang khoi dong may chu Thoi Khoa Bieu TKB...
echo ==================================================
".venv\Scripts\python.exe" server.py
if errorlevel 1 (
    echo.
    echo [LOI] Khong the chay bang python trong .venv, dang thu voi python he thong...
    python server.py
)
pause
