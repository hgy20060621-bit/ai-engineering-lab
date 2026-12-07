"""Asynchronous OpenAI-compatible client with Pydantic Structured Outputs."""

from __future__ import annotations

import time

from openai import AsyncOpenAI, OpenAIError

from .config import get_settings
from .schemas import RiskAssessment

SYSTEM_PROMPT = (
    "你是一名专业的内容合规审核助手。请根据给定文本评估其风险等级"
    "（risk_level 仅限 low、medium、high），给出简明的风险类别（category，如 safe、spam、fraud、harassment、misinformation），"
    "并用简洁中文说明判定依据（reason）。"
)


async def analyze_text(text: str) -> tuple[RiskAssessment, int, int, int]:
    """Asynchronously evaluate text compliance and return structured result with latency and token metrics."""
    settings = get_settings()
    start = time.perf_counter()

    try:
        async with AsyncOpenAI(
            api_key=settings.openai_api_key,
            base_url=settings.openai_base_url,
            timeout=30.0,
        ) as client:
            response = await client.beta.chat.completions.parse(
                model=settings.openai_model,
                messages=[
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": text},
                ],
                response_format=RiskAssessment,
                temperature=0.0,
            )
    except OpenAIError as e:
        raise RuntimeError(f"LLM 调用失败: {e}") from e

    latency_ms = int((time.perf_counter() - start) * 1000)

    assessment = response.choices[0].message.parsed
    if assessment is None:
        raise ValueError("模型未返回结构化结果")

    if response.usage:
        prompt_tokens = response.usage.prompt_tokens
        completion_tokens = response.usage.completion_tokens
    else:
        prompt_tokens = 0
        completion_tokens = 0

    return assessment, latency_ms, prompt_tokens, completion_tokens
