"""REST 路由 — 与 api_contract 对齐"""
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter(prefix="/api/auth")

class RegisterBody(BaseModel):
    username: str
    password: str
    email: str

class LoginBody(BaseModel):
    username: str
    password: str

@router.post("/register")
def register(body: RegisterBody):
    # 模拟基础校验（后续应接入 service + hash）
    if not body.username or not body.password or not body.email:
        raise HTTPException(status_code=400, detail="用户名、密码、邮箱均为必填")
    if len(body.password) < 6:
        raise HTTPException(status_code=400, detail="密码至少6位")
    return {"ok": True, "user": body.username}

@router.post("/login")
def login(body: LoginBody):
    if len(body.password) < 6:
        raise HTTPException(status_code=400, detail="密码过短")
    return {"token": "demo-token"}
