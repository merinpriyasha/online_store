
from app.models.order import Order
from app.models.order_item import OrderItem


# Check whether customer exists
def customer_exists(db, customer_id):

    with db.cursor() as cursor:
        cursor.execute(
            """
            SELECT EXISTS (
                SELECT 1
                FROM customers
                WHERE customer_id = %s
            ) AS customer_exists
            """,
            (customer_id,)
        )

        result = cursor.fetchone()

    return result["customer_exists"]


# Retrieve product and lock its row
def get_product_for_update(db, product_id):

    with db.cursor() as cursor:
        cursor.execute(
            """
            SELECT product_id, price, stock_quantity
            FROM products
            WHERE product_id = %s
            FOR UPDATE
            """,
            (product_id,)
        )

        return cursor.fetchone()


# Insert the main order record
def insert_order(db, customer_id, total_amount):

    with db.cursor() as cursor:
        cursor.execute(
            """
            INSERT INTO orders (
                customer_id,
                total_amount,
                order_status
            )
            VALUES (%s, %s, 'Pending')
            RETURNING *
            """,
            (customer_id, total_amount)
        )

        return cursor.fetchone()


# Insert an individual order item
def insert_order_item(
    db,
    order_id,
    product_id,
    quantity,
    unit_price,
    subtotal
):

    with db.cursor() as cursor:
        cursor.execute(
            """
            INSERT INTO order_items (
                order_id,
                product_id,
                quantity,
                unit_price,
                subtotal
            )
            VALUES (%s, %s, %s, %s, %s)
            RETURNING *
            """,
            (
                order_id,
                product_id,
                quantity,
                unit_price,
                subtotal
            )
        )

        return cursor.fetchone()


# Reduce product stock
def reduce_product_stock(db, product_id, quantity):

    with db.cursor() as cursor:
        cursor.execute(
            """
            UPDATE products
            SET stock_quantity = stock_quantity - %s
            WHERE product_id = %s
            """,
            (quantity, product_id)
        )


# Retrieve order items
def get_order_items(db, order_id):

    with db.cursor() as cursor:
        cursor.execute(
            """
            SELECT *
            FROM order_items
            WHERE order_id = %s
            ORDER BY order_item_id
            """,
            (order_id,)
        )

        return cursor.fetchall()


# Convert database records into Order objects
def map_order(db, order_data):

    if order_data is None:
        return None

    items_data = get_order_items(
        db,
        order_data["order_id"]
    )

    items = [
        OrderItem(**item_data)
        for item_data in items_data
    ]

    return Order(
        order_id=order_data["order_id"],
        customer_id=order_data["customer_id"],
        order_date=order_data["order_date"],
        total_amount=order_data["total_amount"],
        order_status=order_data["order_status"],
        items=items
    )


# Retrieve all orders
def get_all_orders(db):

    with db.cursor() as cursor:
        cursor.execute(
            """
            SELECT *
            FROM orders
            ORDER BY order_id DESC
            """
        )

        orders_data = cursor.fetchall()

    return [
        map_order(db, order)
        for order in orders_data
    ]


# Retrieve an order by ID
def get_order_by_id(db, order_id):

    with db.cursor() as cursor:
        cursor.execute(
            """
            SELECT *
            FROM orders
            WHERE order_id = %s
            """,
            (order_id,)
        )

        order_data = cursor.fetchone()

    return map_order(db, order_data)


# Retrieve orders belonging to a customer
def get_orders_by_customer(db, customer_id):

    with db.cursor() as cursor:
        cursor.execute(
            """
            SELECT *
            FROM orders
            WHERE customer_id = %s
            ORDER BY order_id DESC
            """,
            (customer_id,)
        )

        orders_data = cursor.fetchall()

    return [
        map_order(db, order)
        for order in orders_data
    ]


# Lock an order before changing its status
def get_order_for_update(db, order_id):

    with db.cursor() as cursor:
        cursor.execute(
            """
            SELECT *
            FROM orders
            WHERE order_id = %s
            FOR UPDATE
            """,
            (order_id,)
        )

        return cursor.fetchone()


# Update order status
def update_order_status(db, order_id, order_status):

    with db.cursor() as cursor:
        cursor.execute(
            """
            UPDATE orders
            SET order_status = %s
            WHERE order_id = %s
            RETURNING *
            """,
            (order_status, order_id)
        )

        return cursor.fetchone()


# Lock order items when cancelling an order
def get_order_items_for_update(db, order_id):

    with db.cursor() as cursor:
        cursor.execute(
            """
            SELECT *
            FROM order_items
            WHERE order_id = %s
            ORDER BY product_id
            FOR UPDATE
            """,
            (order_id,)
        )

        return cursor.fetchall()


# Restore product stock
def restore_product_stock(db, product_id, quantity):

    with db.cursor() as cursor:
        cursor.execute(
            """
            UPDATE products
            SET stock_quantity = stock_quantity + %s
            WHERE product_id = %s
            """,
            (quantity, product_id)
        )
