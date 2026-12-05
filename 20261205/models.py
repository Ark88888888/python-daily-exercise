# Pydantic 模型：定义数据长什么样
from datetime import date
from enum import Enum
from pydantic import BaseModel, Field

class CategoryEnum(str, Enum):
    CANYIN = "餐饮"
    JIAOTONG = "交通"
    GOUWU = "购物"

class BillRecord(BaseModel):
    date: date                          # "2026-11-28" 自动转 date
    category: CategoryEnum              # 只允许三个分类
    amount: float = Field(gt=0)    # 必须大于 0
    note: str = ""                      # 备注可选
