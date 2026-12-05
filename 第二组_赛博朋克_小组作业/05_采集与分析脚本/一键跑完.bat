@echo off
chcp 65001 >nul
cd /d %~dp0
python 01_字幕清洗.py
if errorlevel 1 goto end
python 02_词频统计.py
python 03_角色提及.py
:end
pause
