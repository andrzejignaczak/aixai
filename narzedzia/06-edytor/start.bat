@echo off
cd /d %~dp0
start http://127.0.0.1:8765/06-edytor/editor.html
python serve.py
