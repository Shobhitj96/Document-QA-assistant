# Start here (Windows)

DocuMind, the complete project (course sections 1 to 17), changed to use Claude for
answers and a free search model that runs on your laptop. Follow this page for setup:
COURSE-README.md and the guides in `sections/` are the original course notes and still say OpenAI.

## First time

1. Put this folder outside OneDrive, for example `C:\Projects\documind-full`.
2. Open PowerShell in the folder and run:

       uv sync
       copy .env.example .env
       notepad .env

   Paste your Claude key after `ANTHROPIC_API_KEY=`, save, close Notepad. Then:

       uv run python scripts/check_setup.py

## Every time

Double-click `start_documind.bat`. It opens the API in one window and the chat page in
your browser. Keep both windows open. To stop, press Ctrl+C in each.

By hand, in two PowerShell windows:

    uv run python -m app.cli serve
    uv run streamlit run ui/streamlit_app.py

The first time, click **Process Documents**. It reads six sample files and describes the
images in them, so it makes a few Claude calls.

## Good to know

- `WEB_SEARCH=duckduckgo` in `.env` lets questions about the outside world go to a web
  search. Set it to `off` to keep every question inside.
- Never share `.env`: it holds your key.
- Docker is needed only for the optional servers (Qdrant, Redis, Postgres, Grafana).

## Credit and changes

Original: https://github.com/krishnaik06/AIsystemdesign (branch 17-ingestion-workers),
see LICENSE. Changed:

- OpenAI replaced by Claude: answers, routing, grading, images, prices, error messages
- OpenAI embeddings replaced by a local model
- A blank `API_KEY=` in `.env` now means "no key" (it made the API refuse every request)
- Tests updated, `start_documind.bat` and this page added
