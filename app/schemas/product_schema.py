from pydantic import BaseModel, Field, ConfigDict
from decimal import Decimal
from datetime import datetime

# request to create a product
class ProductCreate(BaseModel):
    product_name: str = Field(min_length=2, max_length=150)
    description: str | None = None
    price: Decimal = Field(gt=0, max_digits=10, decimal_places=2)
    stock_quantity: int = Field(ge=0)
    category_id: str = Field(min_length=2, max_length=20)

# request to update the existing product
class ProductUpdate(BaseModel):
    product_name: str = Field(min_length=2, max_length=150)
    description: str | None = None
    price: Decimal = Field(gt=0, max_digits=10, decimal_places=2)
    stock_quantity: int = Field(ge=0)
    category_id: str = Field(min_length=2, max_length=20)


# response
class ProductResponse(BaseModel):
    product_id: str
    product_name: str
    description: str | None
    price: Decimal
    stock_quantity: int
    category_id: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)