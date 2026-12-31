@echo off
rem Starts DocuMind on Windows: the API in one window, the chat page in another.
cd /d "%~dp0"
if not exist .env (
  copy .env.example .env >nul
  echo Paste your Claude key after ANTHROPIC_API_KEY= in Notepad, save, close it, then run this again.
  notepad .env
  exit /b
)
start "DocuMind API" cmd /k uv run python -m app.cli serve
echo Waiting for the API to start...
:wait
timeout /t 2 /nobreak >nul
curl -s -o nul http://127.0.0.1:8000/health
if errorlevel 1 goto wait
uv run streamlit run ui/streamlit_app.py
