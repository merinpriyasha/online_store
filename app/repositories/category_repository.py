from app.models.category import Category

# convert a database dictionary into a Category model
def map_category(category_data):
    if category_data is None:
        return None

    return Category(**category_data)

# create category
def create_category(db, category_name, description):

    try:
        with db.cursor() as cursor:

            query = """
                INSERT INTO categories (
                    category_name,
                    description
                )
                VALUES (%s, %s)
                RETURNING *
            """

            values = (category_name, description)

            cursor.execute(query, values)

            category_data = cursor.fetchone()

        db.commit()

        return map_category(category_data)

    except Exception:
        db.rollback()
        raise


# get all categories
def get_all_categories(db):

    with db.cursor() as cursor:

        query = """
            SELECT *
            FROM categories
            ORDER BY category_id
        """

        cursor.execute(query)

        categories_data = cursor.fetchall()

    return [
        map_category(category)
        for category in categories_data
    ]


# get category by ID
def get_category_by_id(db, category_id):

    with db.cursor() as cursor:

        query = """
            SELECT *
            FROM categories
            WHERE category_id = %s
        """

        cursor.execute(query, (category_id,))

        category_data = cursor.fetchone()

    return map_category(category_data)


# check category name
def get_category_by_name(db, category_name):

    with db.cursor() as cursor:

        query = """
            SELECT *
            FROM categories
            WHERE category_name = %s
        """

        cursor.execute(query, (category_name,))

        category_data = cursor.fetchone()

    return map_category(category_data)


# check whether category has products
def category_has_products(db, category_id):

    with db.cursor() as cursor:

        query = """
            SELECT EXISTS (
                SELECT 1
                FROM products
                WHERE category_id = %s
            ) AS has_products
        """

        cursor.execute(query, (category_id,))

        result = cursor.fetchone()

    return result["has_products"]


# update category
def update_category(
    db,
    category_id,
    category_name,
    description
):

    try:
        with db.cursor() as cursor:

            query = """
                UPDATE categories
                SET
                    category_name = %s,
                    description = %s
                WHERE category_id = %s
                RETURNING *
            """

            values = (
                category_name,
                description,
                category_id
            )

            cursor.execute(query, values)

            category_data = cursor.fetchone()

        db.commit()

        return map_category(category_data)

    except Exception:
        db.rollback()
        raise


def patch_category(db, category_id, update_data):

    try:
        with db.cursor() as cursor:

            query = """
                UPDATE categories
                SET
                    category_name = COALESCE(%s, category_name),
                    description = COALESCE(%s, description)
                WHERE category_id = %s
                RETURNING *
            """

            values = (
                update_data.get("category_name"),
                update_data.get("description"),
                category_id
            )

            cursor.execute(query, values)

            category_data = cursor.fetchone()

        db.commit()

        return map_category(category_data)

    except Exception:
        db.rollback()
        raise

# delete category
def delete_category(db, category_id):

    try:
        with db.cursor() as cursor:

            query = """
                DELETE FROM categories
                WHERE category_id = %s
                RETURNING category_id
            """

            cursor.execute(query, (category_id,))

            deleted_category = cursor.fetchone()

        db.commit()

        return deleted_category is not None

    except Exception:
        db.rollback()
        raise
