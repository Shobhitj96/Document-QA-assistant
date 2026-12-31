# DocuMind: a document assistant that shows its evidence

Ask a question about a company's policies, reports or records. DocuMind finds the relevant
passage, answers from it, and shows the exact quote it relied on. If the documents don't
have the answer, it is designed to say so.

In audit, an answer without evidence can't be used, and that is what I wanted from an AI assistant: a source for every statement.

> Based on Krish Naik's open-source course,
> [AI System Design](https://github.com/krishnaik06/AIsystemdesign). I adapted it to run on
> Claude with local search. See [What I changed](#what-i-changed).

## What it does

- **Verified citations:** code checks that each quote really appears in the source passage
- **Hybrid search:** finds text by meaning and by exact words, then reranks the results
- **Self-correction:** if the passages don't help, it rewrites the query and searches again
- **Database questions:** answers "how many claims are pending?" with read-only SQL
- **Tables and charts:** reads tables in PDFs, and describes images so they can be searched
- **Guardrails:** blocks common prompt injection attempts and redacts secrets from answers
- **Cost tracking:** shows the time, tokens and cost of every answer

## How it works

![How DocuMind loads documents and answers questions](docs/how-it-works.png)

## Try these questions

The sample data is about a fictional company, Northwind Labs.

| Question | Expected answer |
|---|---|
| How many unused leave days can I carry forward? | Up to 5, until 31 March |
| What's the hotel limit in Paris? | 160 USD a night (the "any other city" limit) |
| How many expense claims are still pending? | 44, from the database |
| Who is the CEO of Northwind Labs? | It should say it doesn't know |

## Run it

You need [uv](https://docs.astral.sh/uv/) and a
[Claude API key](https://platform.claude.com/settings/keys).

```powershell
uv sync
copy .env.example .env      # then paste your key after ANTHROPIC_API_KEY=
uv run python scripts/check_setup.py
```

On Windows, start everything with `start_documind.bat`. Or use two terminals:

```powershell
uv run python -m app.cli serve
uv run streamlit run ui/streamlit_app.py
```

Then click **Process Documents** in the chat page. More detail is in
[START-HERE.md](START-HERE.md).

## Built with

Python, Claude, LangChain, LangGraph, Chroma, FastEmbed, FastAPI and Streamlit.

| Folder | Purpose |
|---|---|
| `app/ingestion` | Read, split and index documents |
| `app/retrieval` | Search, merge and rerank |
| `app/graph` | The flow that connects the steps |
| `app/generation` | Answers and citation checks |
| `app/guardrails` | Checks on questions, documents and answers |
| `evals`, `tests` | Answer quality and code tests |

## Testing

```powershell
uv run pytest -q                 # offline tests, no API key needed
uv run python -m evals.attacks   # attack filter, free
uv run python -m evals.run       # answer quality on 36 questions, uses the Claude API
```

## What I changed

I made these changes with the help of an AI assistant:

- Replaced OpenAI with Claude for answering, routing, grading and reading images
- Replaced paid embeddings with a model that runs locally, so search needs no second API key
- Fixed a configuration problem: a blank `API_KEY=` made the API reject every request
- Updated the prices, error messages and tests to match
- Added a one-click start file for Windows

## Limits

- The matching passages are sent to the Claude API, so don't load confidential files without
  approval.
- A verified quote shows that the text exists, not that the answer interprets it correctly.
  Important answers still need a person's review.
- Pattern-based guardrails miss some reworded attacks.
- Scanned PDFs without selectable text aren't supported.

## Next

Adapt it to GST circulars and audit documents, with test questions I verify myself.

## Credit and licence

The original project is by Krish Naik:
[krishnaik06/AIsystemdesign](https://github.com/krishnaik06/AIsystemdesign). His guide is kept
in [COURSE-README.md](COURSE-README.md). Licensed under Apache 2.0, see [LICENSE](LICENSE).
