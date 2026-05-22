from typing import Optional

import redis

from app.config import settings

_redis: Optional[redis.Redis] = None


def get_redis() -> redis.Redis:
    global _redis
    if _redis is None:
        _redis = redis.from_url(settings.redis_url, decode_responses=True)
    return _redis


def cache_invalidate_list():
    try:
        r = get_redis()
        r.delete("items:list")
    except Exception:
        pass
