"""FastAPI application entry point for the AI compliance & evaluation backend."""

from __future__ import annotations

from fastapi import FastAPI

app = FastAPI(
    title="AI Compliance & Eval Backend",
    version="0.1.0",
)


@app.get("/health")
async def health() -> dict[str, str]:
    """Health check endpoint."""
    return {"status": "ok"}


# Planned endpoints (WIP): lifespan DB init, POST /analyze, GET /records
