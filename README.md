# AI Engineering Lab（2026 寒假研发实战仓库）

本仓库由 **Antigravity 与 Cursor 共用**，永久保存你的手写算法题解与 AI 应用工程项目。完整 12 周逐周日程表见上层目录 [职业与学习规划.md](../职业与学习规划.md)。

## 目录结构

- `leetcode/`：手写 LeetCode Hot 100 题解与本地 `pytest` 自动测试用例（每周一个子目录，Git 永久留档）
- `backend_project/`：12 月 → 2 月持续演进的《AIGC 内容合规审核 Agent 与自动评测系统》

## 常用命令（全部通过 `uv` 运行，无需手动激活环境）

```bash
# 1. 运行某一道 LeetCode 题的本地测试
uv run pytest leetcode/week01_hash_two_pointers/test_lc0001_two_sum.py

# 2. 运行本周全部算法题测试
uv run pytest leetcode/week01_hash_two_pointers/

# 3. 启动 FastAPI 后端服务（带热重载，打开 http://127.0.0.1:8000/docs 调试）
uv run uvicorn app.main:app --app-dir backend_project --reload

# 4. 运行后端测试 & 代码规范检查
uv run pytest backend_project/tests/
uv run ruff check .
```

## 练习纪律（2026 务实版）

1. **做 `leetcode/` 和写 `backend_project/app/` 核心代码时**：在 Cursor / IDE 右下角**关闭 Copilot / Tab 自动补全**，自己亲手敲完再跑测试。
2. **首次启动后端前**：复制 `.env.example` 为 `.env`，填入你的大模型 API Key（支持 OpenAI、DeepSeek、OpenRouter 等任意兼容接口）。
3. **每日收尾**：每做完 1 题或 1 个接口，用 `git status` / `git add` / `git commit -m "..."` 养成规范提交习惯。
