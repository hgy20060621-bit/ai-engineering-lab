"""
Week 1 任务 5：FastAPI 入口（先跑通 /health，再亲手补全 POST /analyze 和 GET /records）

启动命令：
    uv run uvicorn app.main:app --app-dir backend_project --reload
启动后浏览器打开：
    http://127.0.0.1:8000/docs
"""

from __future__ import annotations

from fastapi import FastAPI

app = FastAPI(
    title="AI Compliance & Eval Backend",
    version="0.1.0",
)


@app.get("/health")
async def health() -> dict[str, str]:
    """最小健康检查接口：用来验证你的 FastAPI 环境已经跑通。"""
    return {"status": "ok"}


# TODO (Week 1):
# 1. 用 FastAPI lifespan 在服务启动时调用 await init_db(...)
# 2. 实现 POST /analyze：接收 AnalyzeRequest -> 异步调大模型 -> 写入 SQLite -> 返回 AnalyzeResponse
# 3. 实现 GET /records：从 SQLite 查出最近的历史记录列表
