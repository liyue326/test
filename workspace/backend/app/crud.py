from sqlalchemy.orm import Session

from app import models, schemas
from app.redis_client import cache_invalidate_list


def list_items(db: Session, skip: int = 0, limit: int = 100):
    q = db.query(models.Item).offset(skip).limit(limit)
    return q.all()


def get_item(db: Session, item_id: int):
    return db.query(models.Item).filter(models.Item.id == item_id).first()


def create_item(db: Session, data: schemas.ItemCreate):
    obj = models.Item(title=data.title, description=data.description)
    db.add(obj)
    db.commit()
    db.refresh(obj)
    cache_invalidate_list()
    return obj


def update_item(db: Session, item_id: int, data: schemas.ItemUpdate):
    obj = get_item(db, item_id)
    if not obj:
        return None
    if data.title is not None:
        obj.title = data.title
    if data.description is not None:
        obj.description = data.description
    db.commit()
    db.refresh(obj)
    cache_invalidate_list()
    return obj


def delete_item(db: Session, item_id: int) -> bool:
    obj = get_item(db, item_id)
    if not obj:
        return False
    db.delete(obj)
    db.commit()
    cache_invalidate_list()
    return True
