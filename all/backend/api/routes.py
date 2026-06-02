from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

class RegisterBody(BaseModel):
    username: str
    password: str
    email: str

class LoginBody(BaseModel):
    username: str
    password: str

class LogoutResponse(BaseModel):
    message: str

router = APIRouter(prefix="/api/auth")

@router.post("/register")
def register(body: RegisterBody):
    return {"ok": True, "user": body.username}

@router.post("/login")
def login(body: LoginBody):
    if len(body.password) < 6:
        raise HTTPException(400, "密码过短")
    return {"token": "demo-token"}

@router.post("/logout", response_model=LogoutResponse)
def logout():
    # 这里可以添加注销逻辑，例如清除session或token等
    return {"message": "Successfully logged out"}