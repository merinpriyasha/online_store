from fastapi import APIRouter, Depends, status
from psycopg import Connection
from app.database.connection import get_db
from app.schemas.customer_schema import (
    CustomerCreate,
    CustomerUpdate,
    CustomerResponse
)
from app.controllers import customer_controller

customer_router = APIRouter(
    prefix="/customers",
    tags=["Customers"]
)

# register a customer
@customer_router.post("/", response_model=CustomerResponse, status_code=status.HTTP_201_CREATED)
def create_customer( customer: CustomerCreate, db: Connection = Depends(get_db) ):
    return customer_controller.create_customer(customer, db)

# retrieve all customers
@customer_router.get("/", response_model=list[CustomerResponse], status_code=status.HTTP_200_OK )
def get_all_customers( db: Connection = Depends(get_db)):
    return customer_controller.get_all_customers(db)

# retrieve a customer by ID
@customer_router.get("/{customer_id}", response_model=CustomerResponse, status_code=status.HTTP_200_OK)
def get_customer_by_id( customer_id: int, db: Connection = Depends(get_db)):
    return customer_controller.get_customer_by_id(
        customer_id, db
    )

# Update customer information
@customer_router.put( "/{customer_id}", response_model=CustomerResponse, status_code=status.HTTP_200_OK)
def update_customer( customer_id: int, customer: CustomerUpdate, db: Connection = Depends(get_db)):
    return customer_controller.update_customer(
        customer_id, customer, db
    )

# Delete a customer
@customer_router.delete("/{customer_id}", status_code=status.HTTP_200_OK)
def delete_customer( customer_id: int, db: Connection = Depends(get_db)):
    return customer_controller.delete_customer(customer_id, db)
