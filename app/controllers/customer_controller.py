from app.services import customer_service

def create_customer(customer, db):
    return customer_service.create_customer(db, customer)

def get_all_customers(db):
    return customer_service.get_all_customers(db)

def get_customer_by_id(customer_id, db):
    return customer_service.get_customer_by_id(db, customer_id)

def update_customer(customer_id, customer, db):
    return customer_service.update_customer(db, customer_id, customer)

def delete_customer(customer_id, db):
    return customer_service.delete_customer(db, customer_id)
