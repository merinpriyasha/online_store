from fastapi import HTTPException, status
from app.repositories import product_repository
from app.repositories import category_repository

def check_category_exists(db, category_id):

    category = category_repository.get_category_by_id(
        db,
        category_id
    )

    if category is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Category not found"
        )


# create product
def create_product(db, product):

    # Check whether the category exists
    check_category_exists(db, product.category_id)

    return product_repository.create_product(
        db,
        product
    )


# retrieve all products
def get_all_products(db):
    return product_repository.get_all_products(db)


# retrieve product by ID
def get_product_by_id(db, product_id):
    product = product_repository.get_product_by_id(
        db,
        product_id
    )

    if product is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found"
        )

    return product


# update product
def update_product(db, product_id, product):

    existing_product = product_repository.get_product_by_id(
        db,
        product_id
    )

    if existing_product is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found"
        )

    # Check whether the new category exists
    check_category_exists(db, product.category_id)

    return product_repository.update_product(
        db,
        product_id,
        product
    )


# delete product
def delete_product(db, product_id):

    existing_product = product_repository.get_product_by_id(
        db,
        product_id
    )

    if existing_product is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found"
        )

    product_repository.delete_product(
        db,
        product_id
    )

    return {
        "message": "Product deleted successfully"
    }


# retrieve products by category
def get_products_by_category(db, category_id):

    check_category_exists(db, category_id)

    return product_repository.get_products_by_category(
        db,
        category_id
    )
