@echo off
cd /d "%USERPROFILE%\vinik-xbox"
call .venv\Scripts\activate.bat
python main.py
pause
