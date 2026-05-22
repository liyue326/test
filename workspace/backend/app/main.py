from __future__ import annotations

import json
import time
from contextlib import asynccontextmanager
from typing import Optional

from fastapi import Depends, FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import text
from sqlalchemy.orm import Session

from app import crud, schemas
from app.config import settings
from app.database import Base, engine, get_db
from app.redis_client import get_redis


def init_db():
    """建表；PostgreSQL 时会轮询等待就绪，SQLite 一次完成。"""
    from sqlalchemy.engine.url import make_url

    url = make_url(str(engine.url))
    attempts = 90 if url.drivername == "postgresql" else 1
    delay_sec = 2 if attempts > 1 else 0
    last_err: Optional[Exception] = None
    for _ in range(attempts):
        try:
            with engine.connect() as conn:
                conn.execute(text("SELECT 1"))
            Base.metadata.create_all(bind=engine)
            return
        except Exception as e:
            last_err = e
            time.sleep(delay_sec)
    raise RuntimeError(f"无法连接数据库（请检查 DATABASE_URL）: {last_err}")


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield


app = FastAPI(title="CRUD API", version="1.0.0", lifespan=lifespan)

origins = [o.strip() for o in settings.cors_origins.split(",") if o.strip()]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins or ["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/items", response_model=list[schemas.ItemOut])
def read_items(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    cache_key = "items:list"
    if skip == 0 and limit >= 100:
        try:
            r = get_redis()
            cached = r.get(cache_key)
            if cached:
                raw = json.loads(cached)
                return [schemas.ItemOut(**x) for x in raw]
        except Exception:
            pass
    items = crud.list_items(db, skip=skip, limit=limit)
    out = [schemas.ItemOut.model_validate(i) for i in items]
    if skip == 0 and limit >= 100:
        try:
            r = get_redis()
            r.set(
                cache_key,
                json.dumps([x.model_dump() for x in out]),
                ex=60,
            )
        except Exception:
            pass
    return out


@app.get("/items/{item_id}", response_model=schemas.ItemOut)
def read_item(item_id: int, db: Session = Depends(get_db)):
    obj = crud.get_item(db, item_id)
    if not obj:
        raise HTTPException(status_code=404, detail="未找到")
    return obj


@app.post("/items", response_model=schemas.ItemOut, status_code=201)
def create_item(payload: schemas.ItemCreate, db: Session = Depends(get_db)):
    return crud.create_item(db, payload)


@app.patch("/items/{item_id}", response_model=schemas.ItemOut)
def update_item(item_id: int, payload: schemas.ItemUpdate, db: Session = Depends(get_db)):
    obj = crud.update_item(db, item_id, payload)
    if not obj:
        raise HTTPException(status_code=404, detail="未找到")
    return obj


@app.delete("/items/{item_id}", status_code=204)
def delete_item(item_id: int, db: Session = Depends(get_db)):
    if not crud.delete_item(db, item_id):
        raise HTTPException(status_code=404, detail="未找到")
