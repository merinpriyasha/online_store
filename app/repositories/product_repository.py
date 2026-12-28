from app.models.product import Product

# convert database dictionary into Product object
def map_product(product_data):

    if product_data is None:
        return None

    return Product(**product_data)


# create product
def create_product(db, product):

    try:
        with db.cursor() as cursor:

            query = """
                INSERT INTO products (
                    product_name,
                    description,
                    price,
                    stock_quantity,
                    category_id
                )
                VALUES (%s, %s, %s, %s, %s)
                RETURNING *
            """

            values = (
                product.product_name,
                product.description,
                product.price,
                product.stock_quantity,
                product.category_id
            )

            cursor.execute(query, values)

            product_data = cursor.fetchone()

        db.commit()

        return map_product(product_data)

    except Exception:
        db.rollback()
        raise


# retrieve all products
def get_all_products(db):

    with db.cursor() as cursor:

        query = """
            SELECT *
            FROM products
            ORDER BY product_id
        """

        cursor.execute(query)

        products_data = cursor.fetchall()

    return [
        map_product(product)
        for product in products_data
    ]


# retrieve product by ID
def get_product_by_id(db, product_id):

    with db.cursor() as cursor:

        query = """
            SELECT *
            FROM products
            WHERE product_id = %s
        """

        cursor.execute(query, (product_id,))

        product_data = cursor.fetchone()

    return map_product(product_data)


# update product
def update_product(db, product_id, product):

    try:
        with db.cursor() as cursor:

            query = """
                UPDATE products
                SET
                    product_name = %s,
                    description = %s,
                    price = %s,
                    stock_quantity = %s,
                    category_id = %s
                WHERE product_id = %s
                RETURNING *
            """

            values = (
                product.product_name,
                product.description,
                product.price,
                product.stock_quantity,
                product.category_id,
                product_id
            )

            cursor.execute(query, values)

            product_data = cursor.fetchone()

        db.commit()

        return map_product(product_data)

    except Exception:
        db.rollback()
        raise


# delete product
def delete_product(db, product_id):

    try:
        with db.cursor() as cursor:

            query = """
                DELETE FROM products
                WHERE product_id = %s
                RETURNING product_id
            """

            cursor.execute(query, (product_id,))

            deleted_product = cursor.fetchone()

        db.commit()

        return deleted_product is not None

    except Exception:
        db.rollback()
        raise


# retrieve products by category ID
def get_products_by_category(db, category_id):

    with db.cursor() as cursor:

        query = """
            SELECT *
            FROM products
            WHERE category_id = %s
            ORDER BY product_id
        """

        cursor.execute(query, (category_id,))

        products_data = cursor.fetchall()

    return [
        map_product(product)
        for product in products_data
    ]
