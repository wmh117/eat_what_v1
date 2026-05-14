"""
美食相关 API 路由
- GET /foods/random-food: 随机获取一道美食
- GET /foods/: 获取美食列表
- POST /foods/: 添加美食（仅限本地访问）
- DELETE /foods/{id}: 删除美食（仅限本地访问）
"""
from fastapi import APIRouter, Depends, HTTPException, Header
import random
from sqlalchemy import func
from sqlalchemy.future import select
from sqlalchemy.ext.asyncio import AsyncSession
import models, schemas
from database import get_db

router = APIRouter(prefix="/foods", tags=["食物管理"])

def check_local_access(x_forwarded_for: str = Header(None), x_real_ip: str = Header(None)):
    client_ip = x_forwarded_for.split(',')[0].strip() if x_forwarded_for and ',' in x_forwarded_for else x_forwarded_for or x_real_ip
    if client_ip not in ["127.0.0.1", "localhost", "::1", None]:
        raise HTTPException(status_code=403, detail="此接口仅限本地访问")

@router.get("/random-food")
async def get_random_food(
    category: str = None,
    location: str = None,
    db: AsyncSession = Depends(get_db)
):
    query = select(models.Food)
    
    if category:
        query = query.where(models.Food.category == category)
    if location:
        query = query.where(models.Food.location.like(f"{location}%"))
    
    query = query.order_by(func.random()).limit(1)

    result = await db.execute(query)
    food = result.scalar_one_or_none()

    if not food:
        return {"msg": "食堂还没进货呢，先去运行 seed.py 吧！"}

    return {
        "id": food.id,
        "name": food.name,
        "category": food.category,
        "location": food.location,
        "message": f"别纠结了，今天就去【{food.location}】吃【{food.name}】！"
    }

@router.get("/", response_model=list[schemas.FoodOut])
async def get_foods(
    category: str = None,
    location: str = None,
    db: AsyncSession = Depends(get_db)
):
    query = select(models.Food)
    
    if category:
        query = query.where(models.Food.category == category)
    if location:
        query = query.where(models.Food.location.like(f"{location}%"))
    
    result = await db.execute(query)
    foods = result.scalars().all()
    
    return foods

@router.post("/", response_model=schemas.FoodOut)
async def create_food(
    food_in: schemas.FoodCreate,
    db: AsyncSession = Depends(get_db),
    _=Depends(check_local_access)
):
    existing_food = await db.execute(
        select(models.Food).where(models.Food.name == food_in.name, models.Food.location == food_in.location)
    )
    if existing_food.scalar_one_or_none():
        raise HTTPException(status_code=400, detail="该美食已存在")
    
    new_food = models.Food(
        name=food_in.name,
        category=food_in.category,
        location=food_in.location
    )
    db.add(new_food)
    await db.commit()
    await db.refresh(new_food)
    
    return new_food

@router.delete("/{food_id}")
async def delete_food(
    food_id: int,
    db: AsyncSession = Depends(get_db),
    _=Depends(check_local_access)
):
    result = await db.execute(
        select(models.Food).where(models.Food.id == food_id)
    )
    food = result.scalar_one_or_none()
    
    if not food:
        raise HTTPException(status_code=404, detail="美食不存在")
    
    await db.delete(food)
    await db.commit()
    
    return {"msg": f"已删除美食: {food.name}"}
