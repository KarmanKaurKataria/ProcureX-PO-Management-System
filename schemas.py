from pydantic import BaseModel
from typing import List

class Item(BaseModel):
    product_id: int
    quantity: int
    unit_price: float

class POCreate(BaseModel):
    vendor_id: int
    status: str
    items: List[Item]