"""
Week 1 任务 2：数据校验与 Structured Output 模型（Pydantic v2）

你要自己写的内容：
1. AnalyzeRequest(BaseModel)：
   - text: str（用 Field(min_length=1, max_length=2000) 校验非空和长度）
2. RiskAssessment(BaseModel)：给大模型 Structured Outputs 用的严格输出格式
   - risk_level: Literal["low", "medium", "high"]
   - category: str（例如 "safe", "spam", "harassment", "misinformation"）
   - reason: str
3. AnalyzeResponse(BaseModel)：返回给前端/调用方的完整响应
   - id: int
   - assessment: RiskAssessment
   - latency_ms: int
   - prompt_tokens: int
   - completion_tokens: int
"""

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
