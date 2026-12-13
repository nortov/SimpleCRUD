TI ZHOPA

@echo off
cd D:\Soft\dev\_Python\SimpleCRUD\back\.venv\Scripts
call activate.bat
cd D:\Soft\dev\_Python\SimpleCRUD\back\
uvicorn python:app --reload --port 8001