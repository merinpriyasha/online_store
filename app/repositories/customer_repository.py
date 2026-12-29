from app.models.customer import Customer

# convert database dictionary into customer object
def map_customer(customer_data):

    if customer_data is None:
        return None

    return Customer(**customer_data)


# register a customer
def create_customer(db, customer):

    try:
        with db.cursor() as cursor:

            query = """
                INSERT INTO customers (
                    full_name,
                    email,
                    contact_number,
                    delivery_address
                )
                VALUES (%s, %s, %s, %s)
                RETURNING *
            """

            values = (
                customer.full_name,
                str(customer.email),
                customer.contact_number,
                customer.delivery_address
            )

            cursor.execute(query, values)

            customer_data = cursor.fetchone()

        db.commit()

        return map_customer(customer_data)

    except Exception:
        db.rollback()
        raise


# retrieve all customers
def get_all_customers(db):

    with db.cursor() as cursor:

        query = """
            SELECT *
            FROM customers
            ORDER BY customer_id
        """

        cursor.execute(query)

        customers_data = cursor.fetchall()

    return [
        map_customer(customer)
        for customer in customers_data
    ]


# retrieve a customer by ID
def get_customer_by_id(db, customer_id):

    with db.cursor() as cursor:

        query = """
            SELECT *
            FROM customers
            WHERE customer_id = %s
        """

        cursor.execute(query, (customer_id,))

        customer_data = cursor.fetchone()

    return map_customer(customer_data)


# retrieve a customer by email
def get_customer_by_email(db, email):

    with db.cursor() as cursor:

        query = """
            SELECT *
            FROM customers
            WHERE LOWER(email) = LOWER(%s)
        """

        cursor.execute(query, (str(email),))

        customer_data = cursor.fetchone()

    return map_customer(customer_data)


# update customer information
def update_customer(db, customer_id, customer):

    try:
        with db.cursor() as cursor:

            query = """
                UPDATE customers
                SET
                    full_name = %s,
                    email = %s,
                    contact_number = %s,
                    delivery_address = %s
                WHERE customer_id = %s
                RETURNING *
            """

            values = (
                customer.full_name,
                str(customer.email),
                customer.contact_number,
                customer.delivery_address,
                customer_id
            )

            cursor.execute(query, values)

            customer_data = cursor.fetchone()

        db.commit()

        return map_customer(customer_data)

    except Exception:
        db.rollback()
        raise


# delete a customer
def delete_customer(db, customer_id):

    try:
        with db.cursor() as cursor:

            query = """
                DELETE FROM customers
                WHERE customer_id = %s
                RETURNING customer_id
            """

            cursor.execute(query, (customer_id,))

            deleted_customer = cursor.fetchone()

        db.commit()

        return deleted_customer is not None

    except Exception:
        db.rollback()
        raise
