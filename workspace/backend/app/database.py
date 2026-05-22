from pathlib import Path

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

from app.config import settings

# backend/ 目录（保证 SQLite 路径不依赖当前工作目录）
_BACKEND_ROOT = Path(__file__).resolve().parent.parent


def resolve_database_url(url: str) -> str:
    """相对路径的 sqlite URL 固定写到 backend 目录下。"""
    if not url.startswith("sqlite:///"):
        return url
    path_part = url.removeprefix("sqlite:///")
    if path_part.startswith("/"):
        abs_path = Path(path_part).expanduser().resolve()
    else:
        abs_path = (_BACKEND_ROOT / path_part).resolve()
    abs_path.parent.mkdir(parents=True, exist_ok=True)
    return f"sqlite:///{abs_path.as_posix()}"


RESOLVED_DATABASE_URL = resolve_database_url(settings.database_url)


def _sqlite_connect_args(url: str) -> dict:
    if url.startswith("sqlite"):
        return {"connect_args": {"check_same_thread": False}}
    return {}


engine = create_engine(
    RESOLVED_DATABASE_URL,
    pool_pre_ping=not RESOLVED_DATABASE_URL.startswith("sqlite"),
    **_sqlite_connect_args(RESOLVED_DATABASE_URL),
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


class Base(DeclarativeBase):
    pass


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
