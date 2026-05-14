"""
应用配置管理
- 从 .env 文件读取环境变量
- 提供 JWT 和数据库配置
"""
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # 变量名必须和 .env 里的完全一致，大小写不敏感
    SECRET_KEY: str
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60
    DATABASE_URL: str
    # 自动读取 .env 文件
    model_config = SettingsConfigDict(env_file=".env")


# 实例化，以后其他文件直接 import 这个 settings 即可
settings = Settings()