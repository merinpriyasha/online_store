from app.services import order_service

def create_order(order_request, db):
    return order_service.create_order(db, order_request)

def get_all_orders(db):
    return order_service.get_all_orders(db)

def get_order_by_id(order_id, db):
    return order_service.get_order_by_id(db, order_id)

def get_orders_by_customer(customer_id, db):
    return order_service.get_orders_by_customer(
        db, customer_id
    )

def update_order_status(order_id, new_status, db):
    return order_service.update_order_status(
        db, order_id, new_status
    )

def cancel_order(order_id, db):
    return order_service.cancel_order(db, order_id)
