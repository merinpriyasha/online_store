from fastapi import APIRouter, Depends, status
from psycopg import Connection
from app.database.connection import get_db
from app.schemas.product_schema import (
    ProductCreate,
    ProductUpdate,
    ProductResponse
)
from app.controllers import product_controller

product_router = APIRouter(
    prefix="/products",
    tags=["Products"]
)

# create product
@product_router.post("/", response_model=ProductResponse, status_code=status.HTTP_201_CREATED)
def create_product( product: ProductCreate, db: Connection = Depends(get_db)):

    return product_controller.create_product( product, db)

# retrieve all products
@product_router.get("/", response_model=list[ProductResponse],status_code=status.HTTP_200_OK)
def get_all_products( db: Connection = Depends(get_db)):

    return product_controller.get_all_products(db)


# retrieve product by ID
@product_router.get("/{product_id}", response_model=ProductResponse, status_code=status.HTTP_200_OK)
def get_product_by_id(product_id: str, db: Connection = Depends(get_db)):

    return product_controller.get_product_by_id(product_id, db)

# update product
@product_router.put("/{product_id}", response_model=ProductResponse, status_code=status.HTTP_200_OK)
def update_product( product_id: str, product: ProductUpdate, db: Connection = Depends(get_db)):

    return product_controller.update_product( product_id, product, db )

# delete product
@product_router.delete("/{product_id}", status_code=status.HTTP_200_OK)
def delete_product( product_id: str, db: Connection = Depends(get_db)):
    return product_controller.delete_product( product_id, db )

# retrieve products by category
@product_router.get("/category/{category_id}", response_model=list[ProductResponse], status_code=status.HTTP_200_OK )
def get_products_by_category( category_id: str, db: Connection = Depends(get_db)):
    return product_controller.get_products_by_category( category_id, db )
