
from decimal import Decimal

from fastapi import HTTPException, status

from app.repositories import order_repository


# Create a customer order
def create_order(db, order_request):

    # Reject duplicate product IDs in the same order
    product_ids = [
        item.product_id
        for item in order_request.items
    ]

    if len(product_ids) != len(set(product_ids)):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="A product cannot appear more than once in an order"
        )

    # Start one database transaction
    with db.transaction():

        # Check whether customer exists
        if not order_repository.customer_exists(
            db, order_request.customer_id
        ):
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Customer not found"
            )

        order_items_data = []
        total_amount = Decimal("0.00")

        # Lock products in a consistent order
        for requested_item in sorted(
            order_request.items,
            key=lambda item: item.product_id
        ):

            product = order_repository.get_product_for_update(
                db, requested_item.product_id
            )

            # Check product existence
            if product is None:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail=f"Product {requested_item.product_id} not found"
                )

            # Check available stock
            if requested_item.quantity > product["stock_quantity"]:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=(
                        f"Insufficient stock for product "
                        f"{requested_item.product_id}. "
                        f"Available stock: {product['stock_quantity']}"
                    )
                )

            # Get actual price from database
            unit_price = product["price"]

            # Calculate subtotal
            subtotal = unit_price * requested_item.quantity

            # Calculate total
            total_amount += subtotal

            order_items_data.append({
                "product_id": requested_item.product_id,
                "quantity": requested_item.quantity,
                "unit_price": unit_price,
                "subtotal": subtotal
            })

        # Create the main order
        created_order = order_repository.insert_order(
            db,
            order_request.customer_id,
            total_amount
        )

        order_id = created_order["order_id"]

        # Create order items and reduce stock
        for item in order_items_data:

            order_repository.insert_order_item(
                db,
                order_id,
                item["product_id"],
                item["quantity"],
                item["unit_price"],
                item["subtotal"]
            )

            order_repository.reduce_product_stock(
                db,
                item["product_id"],
                item["quantity"]
            )

    # Transaction has committed successfully
    return order_repository.get_order_by_id(db, order_id)


# Retrieve all orders
def get_all_orders(db):

    return order_repository.get_all_orders(db)


# Retrieve order by ID
def get_order_by_id(db, order_id):

    order = order_repository.get_order_by_id(
        db, order_id
    )

    if order is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Order not found"
        )

    return order


# Retrieve orders belonging to a customer
def get_orders_by_customer(db, customer_id):

    if not order_repository.customer_exists(db, customer_id):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Customer not found"
        )

    return order_repository.get_orders_by_customer(
        db, customer_id
    )


# Update order status
def update_order_status(db, order_id, new_status):

    with db.transaction():

        order = order_repository.get_order_for_update(
            db, order_id
        )

        if order is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Order not found"
            )

        # Cancellation must use the dedicated cancel endpoint
        if new_status == "Cancelled":
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Use the cancel order endpoint to cancel an order"
            )

        if order["order_status"] == "Cancelled":
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="A cancelled order cannot be updated"
            )

        order_repository.update_order_status(
            db, order_id, new_status
        )

    return order_repository.get_order_by_id(db, order_id)


# Cancel an order and restore product stock
def cancel_order(db, order_id):

    with db.transaction():

        # Lock the order
        order = order_repository.get_order_for_update(
            db, order_id
        )

        if order is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Order not found"
            )

        # Only these statuses are eligible for cancellation
        eligible_statuses = [
            "Pending",
            "Confirmed",
            "Processing"
        ]

        if order["order_status"] not in eligible_statuses:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="This order cannot be cancelled"
            )

        # Retrieve and lock the order items
        order_items = order_repository.get_order_items_for_update(
            db, order_id
        )

        # Restore the stock for each product
        for item in order_items:

            order_repository.restore_product_stock(
                db,
                item["product_id"],
                item["quantity"]
            )

        # Mark the order as cancelled
        order_repository.update_order_status(
            db,
            order_id,
            "Cancelled"
        )

    return order_repository.get_order_by_id(db, order_id)
