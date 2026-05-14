"""
数据库连接配置
- 创建异步引擎和会话
- 提供数据库连接依赖注入
"""
# 1. 引入异步工具
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker,DeclarativeBase

from config import settings

# 2. 数据库地址
DATABASE_URL = settings.DATABASE_URL
# 3. 创建引擎
engine = create_async_engine(DATABASE_URL, echo=False)

# 4. 创建会话工厂
AsyncSessionLocal = sessionmaker(
    bind=engine, 
    class_=AsyncSession, 
    expire_on_commit=False
)
#sessionmaker 是个模板
class Base(DeclarativeBase):
    pass
# 5. 租借连接的函数
async def get_db():
    async with AsyncSessionLocal() as session:
        yield session



