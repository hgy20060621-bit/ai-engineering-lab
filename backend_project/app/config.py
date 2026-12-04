"""
Week 1 任务 1：环境变量配置（Pydantic Settings v2）

你要自己写的内容：
1. 定义 Settings(BaseSettings)，读取 .env 里的：
   - openai_api_key: str
   - openai_base_url: str = "https://api.openai.com/v1"
   - openai_model: str = "gpt-4o-mini"
   - db_path: str = "backend_project/compliance_eval.db"
2. 使用 model_config = SettingsConfigDict(env_file=".env", extra="ignore")
3. 暴露一个获取配置的实例或函数（如 get_settings()）
"""

from __future__ import annotations

from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):

    openai_api_key: str
    openai_base_url: str = "https://api.openai.com/v1"
    openai_model: str = "gpt-4o-mini"
    db_path: str = "backend_project/compliance_eval.db"

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

@lru_cache
def get_settings() -> Settings:
    return Settings()
