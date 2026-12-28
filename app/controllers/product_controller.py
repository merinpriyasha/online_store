from app.services import product_service

# create product
def create_product(product, db):
    return product_service.create_product( db, product )

# retrieve all products
def get_all_products(db):
    return product_service.get_all_products(db)

# retrieve product by ID
def get_product_by_id(product_id, db):
    return product_service.get_product_by_id( db, product_id )

# update product
def update_product(product_id, product, db):
    return product_service.update_product( db, product_id, product )

# delete product
def delete_product(product_id, db):
    return product_service.delete_product( db, product_id )

# retrieve products by category
def get_products_by_category(category_id, db):
    return product_service.get_products_by_category( db, category_id )
