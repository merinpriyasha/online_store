from pydantic import BaseModel, Field, ConfigDict
from datetime import datetime
from decimal import Decimal
from typing import Literal

OrderStatus = Literal[
    "Pending",
    "Confirmed",
    "Processing",
    "Shipped",
    "Delivered",
    "Cancelled"
]

# one product requested by the customer
class OrderItemCreate(BaseModel):
    product_id: str = Field(min_length=2, max_length=20)
    quantity: int = Field(gt=0)


# request for creating an order
class OrderCreate(BaseModel):
    customer_id: str = Field(min_length=2, max_length=20)
    items: list[OrderItemCreate] = Field(min_length=1)


# request for updating order status
class OrderStatusUpdate(BaseModel):
    order_status: OrderStatus


# response for an individual order item
class OrderItemResponse(BaseModel):
    order_item_id: str
    order_id: str
    product_id: str
    quantity: int
    unit_price: Decimal
    subtotal: Decimal

    model_config = ConfigDict(from_attributes=True)


# response for an order
class OrderResponse(BaseModel):
    order_id: str
    customer_id: str
    order_date: datetime
    total_amount: Decimal
    order_status: OrderStatus
    items: list[OrderItemResponse]

    model_config = ConfigDict(from_attributes=True)
