from pydantic import BaseModel, Field, EmailStr, ConfigDict
from datetime import datetime

# registering a customer
class CustomerCreate(BaseModel):
    full_name: str = Field(min_length=2, max_length=150)
    email: EmailStr
    contact_number: str = Field(pattern=r"^(0[0-9]{9}|\+94[0-9]{9})$")
    delivery_address: str = Field(min_length=5)


# updating customer information
class CustomerUpdate(BaseModel):
    full_name: str = Field(min_length=2, max_length=150)
    email: EmailStr
    contact_number: str = Field( pattern=r"^(0[0-9]{9}|\+94[0-9]{9})$")
    delivery_address: str = Field(min_length=5)


# returning customer information
class CustomerResponse(BaseModel):
    customer_id: int
    full_name: str
    email: EmailStr
    contact_number: str
    delivery_address: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
