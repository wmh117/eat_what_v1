"""
数据库模型定义
- Food: 美食表，存储菜品名称、分类和位置
"""
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, UniqueConstraint
from database import Base

class Food(Base):
    __tablename__ = 'foods'
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    category: Mapped[str] = mapped_column(String(20), nullable=False)  # 正餐
    location: Mapped[str] = mapped_column(String(50), nullable=False)  # 西苑/东苑/北苑
    
    __table_args__ = (
        UniqueConstraint('name', 'location', name='_name_location_uc'),
    )
