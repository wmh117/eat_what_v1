"""
Pydantic 模型定义
- FoodCreate: 创建美食的请求模型
- FoodOut: 返回美食的响应模型
"""
from pydantic import BaseModel, ConfigDict, Field
from typing import Optional

class FoodCreate(BaseModel):
    name: str
    category: str = Field(description="早中晚餐")
    location: str = Field(description="西苑东苑北苑")

class FoodOut(BaseModel):
    id: int
    name: str
    category: str
    location: str

    model_config = ConfigDict(from_attributes=True)
