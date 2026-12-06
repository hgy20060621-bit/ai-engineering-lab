# AI Engineering Lab

Asynchronous Python backend and evaluation toolkit for LLM structured compliance auditing and LLM-as-a-Judge bias evaluation experiments.

## Tech Stack

- **Runtime & Package Management**: Python 3.11+, `uv`
- **Backend & Validation**: FastAPI, Pydantic v2, `pydantic-settings`
- **LLM Integration**: `openai` (`AsyncOpenAI` with Structured Outputs), latency & token usage tracking
- **Storage & Tooling**: `aiosqlite`, `pytest`, `ruff`

## Repository Structure

```text
ai_engineering_lab/
├── backend_project/
│   ├── app/
│   │   ├── config.py       # Environment configuration via pydantic-settings
│   │   ├── schemas.py      # Pydantic v2 request/response & Structured Output models
│   │   ├── llm_client.py   # AsyncOpenAI Structured Outputs client + latency/token metrics
│   │   ├── db.py           # Async SQLite persistence layer (WIP)
│   │   └── main.py         # FastAPI entry point (/health active; /analyze & /records WIP)
│   └── tests/
│       └── test_health.py  # FastAPI smoke test
└── leetcode/               # Python 3.11 algorithm & data structure implementations + pytest suites
```

## Quick Start

```bash
# 1. Install dependencies
uv sync

# 2. Configure environment variables
cp .env.example .env
# Edit .env and set OPENAI_API_KEY (and optional OPENAI_BASE_URL / OPENAI_MODEL)

# 3. Start the FastAPI server
uv run uvicorn app.main:app --app-dir backend_project --reload
# Open http://127.0.0.1:8000/docs

# 4. Run tests & linter
PYTHONPATH=backend_project uv run pytest backend_project/tests/ leetcode/
uv run ruff check .
```

## Roadmap

- [x] Environment configuration (`pydantic-settings`) & Pydantic v2 structured schemas
- [x] Async OpenAI-compatible client with Structured Outputs, latency & token tracking
- [ ] Async SQLite persistence (`aiosqlite`) & FastAPI `POST /analyze` + `GET /records` endpoints
- [ ] LLM-as-a-Judge pairwise position-swapping & CoT rubric bias evaluation scripts (MT-Bench / RewardBench)
