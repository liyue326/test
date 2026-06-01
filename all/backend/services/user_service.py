from typing import Optional
from backend.models.user import User
from sqlalchemy.orm import Session
from sqlalchemy import create_engine, Column, Integer, String, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

Base = declarative_base()

class UserDB(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True)
    username = Column(String, unique=True, nullable=False)
    email = Column(String, unique=True, nullable=False)
    password_hash = Column(String, nullable=False)
    created_at = Column(DateTime, default=datetime.now)

# 数据库连接配置
SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 获取数据库会话
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# 获取当前用户
def get_current_user(db: Session = Depends(get_db)) -> User:
    # 这里需要实现具体的用户认证逻辑，例如从 token 中解析用户信息
    # 示例中返回一个默认用户
    return User(id=1, username="test_user", email="test@example.com", password_hash="hashed_password", created_at=datetime.now())

# 通过用户ID获取用户
def get_user_by_id(user_id: int, db: Session = Depends(get_db)) -> Optional[User]:
    user_db = db.query(UserDB).filter(UserDB.id == user_id).first()
    if not user_db:
        return None
    return User(
        id=user_db.id,
        username=user_db.username,
        email=user_db.email,
        password_hash=user_db.password_hash,
        created_at=user_db.created_at
    )