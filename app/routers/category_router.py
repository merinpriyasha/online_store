from fastapi import APIRouter, Depends, status
from psycopg import Connection
from app.database.connection import get_db
from app.schemas.category_schema import (
    CategoryCreate,
    CategoryUpdate,
    CategoryPatch,
    CategoryResponse
)
from app.controllers import category_controller


category_router = APIRouter(
    prefix="/categories",
    tags=["Categories"]
)

# create category
@category_router.post("/", response_model=CategoryResponse, status_code=status.HTTP_201_CREATED )
def create_category( category: CategoryCreate, db: Connection = Depends(get_db)):

    return category_controller.create_category( category, db )

# get all categories
@category_router.get("/", response_model=list[CategoryResponse], status_code=status.HTTP_200_OK)
def get_all_categories( db: Connection = Depends(get_db)):

    return category_controller.get_all_categories(db)

# get category by ID
@category_router.get("/{category_id}", response_model=CategoryResponse,status_code=status.HTTP_200_OK)
def get_category_by_id( category_id: str, db: Connection = Depends(get_db)):

    return category_controller.get_category_by_id( category_id, db)

# update category
@category_router.put("/{category_id}", response_model=CategoryResponse, status_code=status.HTTP_200_OK)
def update_category( category_id: str, category: CategoryUpdate, db: Connection = Depends(get_db)):
    return category_controller.update_category( category_id, category, db)

@category_router.patch("/{category_id}", response_model=CategoryResponse,status_code=status.HTTP_200_OK)
def patch_category( category_id: str, category: CategoryPatch, db: Connection = Depends(get_db)):

    return category_controller.patch_category( category_id, category, db)

# delete category
@category_router.delete("/{category_id}", status_code=status.HTTP_200_OK)
def delete_category( category_id: str, db: Connection = Depends(get_db)):
    category_controller.delete_category( category_id, db)
    return {
        "message": "Category deleted successfully"
    }
