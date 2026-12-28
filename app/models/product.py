from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal

@dataclass
class Product:
    product_id: int
    product_name: str
    description: str | None
    price: Decimal
    stock_quantity: int
    category_id: int
    created_at: datetime

