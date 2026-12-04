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
