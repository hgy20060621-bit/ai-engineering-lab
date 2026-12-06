"""
Week 1 任务 3：异步大模型客户端（AsyncOpenAI + Structured Outputs）

你要自己写的内容：
1. 使用 openai.AsyncOpenAI(api_key=..., base_url=..., timeout=30.0)
2. 写一个 async def analyze_text(text: str) -> tuple[RiskAssessment, int, int, int]：
   - 用 time.perf_counter() 计算接口耗时 latency_ms
   - 异步调用大模型并强制按 RiskAssessment 的 JSON Schema 输出
     （优先尝试 client.beta.chat.completions.parse(..., response_format=RiskAssessment)；
      若所用国产兼容接口不支持 parse，则用 response_format={"type": "json_object"} + RiskAssessment.model_validate_json()）
   - 做好 try/except 捕获超时或 API 错误，不要让服务直接 500 裸奔
   - 返回 (assessment, latency_ms, prompt_tokens, completion_tokens)
"""

from __future__ import annotations

import time

from openai import AsyncOpenAI, OpenAIError

from .config import get_settings
from .schemas import RiskAssessment

settings = get_settings()

async def analyze_text(text: str) -> tuple[RiskAssessment, int, int, int]:
    client = AsyncOpenAI(api_key = settings.openai_api_key, base_url = settings.openai_base_url, timeout=30.0)
    start = time.perf_counter()

    try:
        response = await client.beta.chat.completions.parse(
        model=settings.openai_model,
        messages=[{"role": "system", "content": "你是内容合规审核助手..."}, {"role": "user", "content": text}],
        response_format=RiskAssessment,
        temperature=0.0
      ) 
    except OpenAIError as e:
       raise RuntimeError(f"LLM 调用失败: {e}") from e

    latency_ms = int((time.perf_counter() - start) * 1000)

    assessment = response.choices[0].message.parsed

    if assessment is None: 
       raise ValueError("模型未返回结构化结果")
    
    if response.usage:
       prompt_tokens = response.usage.prompt_tokens 
    else:
       return 0

    if response.usage:
       completion_tokens = response.usage.completion_tokens
    else:
       return 0
   
    return assessment, latency_ms, prompt_tokens, completion_tokens
