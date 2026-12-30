from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal

@dataclass
class Product:
    product_id: str
    product_name: str
    description: str | None
    price: Decimal
    stock_quantity: int
    category_id: str
    created_at: datetime

