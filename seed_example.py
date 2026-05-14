"""
示例数据填充脚本
- 向数据库填充初始美食数据
- 会检查重复，不会覆盖已有数据
- 复制此文件为 seed.py 并修改为你自己的数据
- 运行方式: python seed.py
"""
import asyncio
from database import get_db, Base, engine
import models

async def init_data():
    async with engine.begin() as conn:
        # 确保表已创建
        await conn.run_sync(Base.metadata.create_all)
    
    async with get_db() as db:
        # 示例数据 - 请替换为你自己的菜品
        foods_data = [
            {"name": "黄焖鸡米饭", "category": "正餐", "location": "西苑"},
            {"name": "麻辣烫", "category": "正餐", "location": "西苑"},
            {"name": "螺蛳粉", "category": "正餐", "location": "东苑"},
            {"name": "煎饼果子", "category": "正餐", "location": "东苑"},
            {"name": "刀削面", "category": "正餐", "location": "北苑"},
            {"name": "水饺", "category": "正餐", "location": "北苑"},
        ]
        
        for food_data in foods_data:
            # 检查是否已存在
            existing = await db.execute(
                models.select(models.Food).where(
                    models.Food.name == food_data["name"],
                    models.Food.location == food_data["location"]
                )
            )
            if not existing.scalar_one_or_none():
                new_food = models.Food(**food_data)
                db.add(new_food)
        
        await db.commit()
        print("数据初始化完成！")

if __name__ == "__main__":
    asyncio.run(init_data())