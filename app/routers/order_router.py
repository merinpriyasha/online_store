from fastapi import APIRouter, Depends, status
from psycopg import Connection
from app.database.connection import get_db
from app.schemas.order_schema import (
    OrderCreate,
    OrderResponse,
    OrderStatusUpdate
)
from app.controllers import order_controller

order_router = APIRouter(
    prefix="/orders",
    tags=["Orders"]
)

# Create a customer order
@order_router.post("/", response_model=OrderResponse, status_code=status.HTTP_201_CREATED )
def create_order( order_request: OrderCreate, db: Connection = Depends(get_db) ):
    return order_controller.create_order(
        order_request, db
    )

# Retrieve all orders
@order_router.get( "/", response_model=list[OrderResponse], status_code=status.HTTP_200_OK )
def get_all_orders( db: Connection = Depends(get_db) ):
    return order_controller.get_all_orders(db)

# Retrieve orders belonging to a specific customer
@order_router.get("/customer/{customer_id}", response_model=list[OrderResponse], status_code=status.HTTP_200_OK )
def get_orders_by_customer( customer_id: str, db: Connection = Depends(get_db)):
    return order_controller.get_orders_by_customer(
        customer_id, db
    )

# Update order status
@order_router.patch("/{order_id}/status", response_model=OrderResponse, status_code=status.HTTP_200_OK)
def update_order_status( order_id: str, request: OrderStatusUpdate, db: Connection = Depends(get_db)):
    return order_controller.update_order_status(
        order_id,
        request.order_status,
        db
    )

# Cancel an order
@order_router.patch("/{order_id}/cancel", response_model=OrderResponse, status_code=status.HTTP_200_OK)
def cancel_order( order_id: str, db: Connection = Depends(get_db) ):
    return order_controller.cancel_order(
        order_id, db
    )

# Retrieve an order by ID
@order_router.get("/{order_id}", response_model=OrderResponse, status_code=status.HTTP_200_OK)
def get_order_by_id( order_id: str, db: Connection = Depends(get_db)):
    return order_controller.get_order_by_id(
        order_id, db
    )
