"""
Week 1 任务 4：异步 SQLite 持久化（aiosqlite）

你要自己写的内容：
1. async def init_db(db_path: str) -> None：
   - 建一张 analysis_records 表（id, input_text, risk_level, category, reason,
     latency_ms, prompt_tokens, completion_tokens, created_at）
2. async def save_record(...) -> int：
   - 使用参数化 SQL（? 占位符，防止 SQL 注入！）插入记录并返回新记录的 id
3. async def list_records(db_path: str, limit: int = 20) -> list[dict]：
   - 按 id 倒序查出最近 limit 条记录
"""

from __future__ import annotations
