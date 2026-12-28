from fastapi import HTTPException, status
from psycopg.errors import UniqueViolation, ForeignKeyViolation
from app.repositories import category_repository

# create category
def create_category(db, category):

    existing_category = category_repository.get_category_by_name(
        db,
        category.category_name
    )

    if existing_category:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Category already exists"
        )

    try:
        return category_repository.create_category(
            db,
            category.category_name,
            category.description
        )

    except UniqueViolation:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Category name already exists"
        )


# get all categories
def get_all_categories(db):
    return category_repository.get_all_categories(db)


# get category by ID
def get_category_by_id(db, category_id):

    category = category_repository.get_category_by_id(
        db,
        category_id
    )

    if category is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Category not found"
        )

    return category


# update category
def update_category(db, category_id, category):

    existing_category = category_repository.get_category_by_id(
        db,
        category_id
    )

    if existing_category is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Category not found"
        )

    category_with_same_name = category_repository.get_category_by_name(
        db,
        category.category_name
    )

    if (
        category_with_same_name is not None
        and category_with_same_name.category_id != category_id
    ):
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Another category already uses this name"
        )

    try:
        return category_repository.update_category(
            db,
            category_id,
            category.category_name,
            category.description
        )

    except UniqueViolation:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Category name already exists"
        )


def patch_category(db, category_id, category):

    existing_category = category_repository.get_category_by_id(
        db,
        category_id
    )

    if existing_category is None:
        raise HTTPException(
            status_code=404,
            detail="Category not found"
        )

    update_data = category.model_dump(exclude_unset=True)

    if not update_data:
        raise HTTPException(
            status_code=400,
            detail="Provide at least one field to update"
        )

    if "category_name" in update_data:
        category_with_same_name = (
            category_repository.get_category_by_name(
                db,
                update_data["category_name"]
            )
        )

        if (
            category_with_same_name is not None
            and category_with_same_name.category_id != category_id
        ):
            raise HTTPException(
                status_code=409,
                detail="Another category already uses this name"
            )

    return category_repository.patch_category(
        db,
        category_id,
        update_data
    )


# delete category
def delete_category(db, category_id):

    existing_category = category_repository.get_category_by_id(
        db,
        category_id
    )

    if existing_category is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Category not found"
        )

    # prevent deletion if products use this category
    has_products = category_repository.category_has_products(
        db,
        category_id
    )

    if has_products:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Cannot delete this category because products are assigned to it"
        )

    try:
        return category_repository.delete_category(
            db,
            category_id
        )

    except ForeignKeyViolation:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Cannot delete this category because it is being used by another record"
        )
