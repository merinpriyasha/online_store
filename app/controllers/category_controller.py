from app.services import category_service

# create category
def create_category(category, db):
    return category_service.create_category(db, category)

# get all categories
def get_all_categories(db):
    return category_service.get_all_categories(db)

# get category by ID
def get_category_by_id(category_id, db):
    return category_service.get_category_by_id( db, category_id)

# update category
def update_category(category_id, category, db):
    return category_service.update_category( db, category_id, category)

def patch_category(category_id, category, db):
    return category_service.patch_category( db, category_id, category)

# delete category
def delete_category(category_id, db):
    return category_service.delete_category( db, category_id)
