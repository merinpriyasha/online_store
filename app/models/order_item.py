from dataclasses import dataclass
from decimal import Decimal

@dataclass
class OrderItem:
    order_item_id: str
    order_id: str
    product_id: str
    quantity: int
    unit_price: Decimal
    subtotal: Decimal
