@echo off
title Discord Voice Bot
color 0A

:: Navigate to the folder where this batch file is located
cd /d "%~dp0"

echo ===================================================
echo             Discord Voice-Greeting Bot
echo ===================================================
echo.
echo Starting bot...
echo.

:: Run the bot using the virtual environment's Python
"..\.venv\Scripts\python.exe" bot.py

:: Pause if the bot crashes or is stopped
echo.
pause
