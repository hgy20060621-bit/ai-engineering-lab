"""Pydantic v2 request, structured LLM output, and response schemas."""

from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field


class AnalyzeRequest(BaseModel):
    text: str = Field(min_length=1, max_length=2000)

class RiskAssessment(BaseModel):
    risk_level: Literal["low", "medium", "high"]
    category: str
    reason: str

class AnalyzeResponse(BaseModel):
    id: int
    assessment: RiskAssessment
    latency_ms: int
    prompt_tokens: int
    completion_tokens: int
