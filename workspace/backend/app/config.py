from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    # 默认 SQLite，无需 Docker / 本机 PostgreSQL。改用 PG 时设置 DATABASE_URL=postgresql://...
    database_url: str = "sqlite:///data/app.db"
    # 未装 Redis 时可保留默认；连接失败时列表缓存会自动跳过
    redis_url: str = "redis://localhost:6379/0"
    cors_origins: str = "http://localhost:5173"


settings = Settings()
