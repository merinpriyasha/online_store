from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal
from app.models.order_item import OrderItem

@dataclass
class Order:
    order_id: str
    customer_id: str
    order_date: datetime
    total_amount: Decimal
    order_status: str
    items: list[OrderItem]
