from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(prefix="/api/auth")

class LoginBody(BaseModel):
    username: str
    password: str

def login(body: LoginBody):
    # 模拟登录逻辑
    return {"ok": True, "message": "登录成功"}

@router.post("/login")
async def login_route(body: LoginBody):
    return login(body)

@router.post("/register")
async def register_route(body: LoginBody):
    # 模拟注册逻辑
    return {"ok": True, "message": "注册成功"}
