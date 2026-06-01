from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from typing import Optional, Dict, Any
from backend.models.user import User
from backend.services.user_service import get_current_user, get_user_by_id

router = APIRouter(prefix="/api/users")

class UserResponse(BaseModel):
    id: int
    username: str
    email: str
    created_at: str

def get_user_info(user: User) -> UserResponse:
    return UserResponse(
        id=user.id,
        username=user.username,
        email=user.email,
        created_at=user.created_at.isoformat()
    )

@router.get("/me")
async def get_me(current_user: User = Depends(get_current_user)) -> Dict[str, Any]:
    return {
        "ok": True,
        "data": get_user_info(current_user).dict()
    }

@router.get("/{user_id}")
async def get_user(user_id: int) -> Dict[str, Any]:
    user = get_user_by_id(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return {
        "ok": True,
        "data": get_user_info(user).dict()
    }