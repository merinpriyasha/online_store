from fastapi import HTTPException, status
from psycopg.errors import UniqueViolation, ForeignKeyViolation
from app.repositories import customer_repository

# register a customer
def create_customer(db, customer):

    # check whether the email already exists
    existing_customer = customer_repository.get_customer_by_email(
        db, customer.email
    )

    if existing_customer is not None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email address already registered"
        )

    try:
        return customer_repository.create_customer(db, customer)

    except UniqueViolation:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email address already registered"
        )

# retrieve all customers
def get_all_customers(db):

    return customer_repository.get_all_customers(db)


# retrieve a customer by ID
def get_customer_by_id(db, customer_id):

    customer = customer_repository.get_customer_by_id(
        db, customer_id
    )

    if customer is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Customer not found"
        )

    return customer


# update customer information
def update_customer(db, customer_id, customer):

    existing_customer = customer_repository.get_customer_by_id(
        db, customer_id
    )

    if existing_customer is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Customer not found"
        )

    # check whether another customer uses this email
    customer_with_email = customer_repository.get_customer_by_email(
        db, customer.email
    )

    if (
        customer_with_email is not None
        and customer_with_email.customer_id != customer_id
    ):
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email address already registered"
        )

    try:
        return customer_repository.update_customer(
            db, customer_id, customer
        )

    except UniqueViolation:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email address already registered"
        )


# delete a customer
def delete_customer(db, customer_id):

    existing_customer = customer_repository.get_customer_by_id(
        db, customer_id
    )

    if existing_customer is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Customer not found"
        )

    try:
        customer_repository.delete_customer(db, customer_id)

        return {"message": "Customer deleted successfully"}

    except ForeignKeyViolation:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Cannot delete this customer because related records exist"
        )
