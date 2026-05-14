"""
数据库表初始化脚本
- 创建数据库表结构（不会删除现有数据）
- 需要先配置好 .env 中的数据库连接
- 运行方式: python init_db.py
"""
import asyncio
import models
from database import engine

async def create_tables():
    async with engine.begin() as conn:
        # await conn.run_sync(models.Base.metadata.drop_all)
        await conn.run_sync(models.Base.metadata.create_all)
    print("数据库表创建成功！")

if __name__ == "__main__":
    asyncio.run(create_tables())