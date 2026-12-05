@echo off
chcp 65001 >nul
title Anaconda Prompt - Hello World
set PYTHONIOENCODING=utf-8
call "C:\Users\donganze\anaconda3\Scripts\activate.bat"
cls
echo (base) conda environment activated.
echo.
type hello.py
echo.
python hello.py
echo.
cmd /k
