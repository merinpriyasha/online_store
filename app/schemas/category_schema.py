from pydantic import BaseModel, Field, ConfigDict
from datetime import datetime

class CategoryCreate(BaseModel):
    category_name: str = Field(min_length=2, max_length=100)
    description: str | None = None

class CategoryUpdate(BaseModel):
    category_name: str = Field(min_length=2, max_length=100)
    description: str | None = None

class CategoryPatch(BaseModel):
    category_name: str | None = Field(
        default=None,
        min_length=2,
        max_length=100
    )

    description: str | None = None

class CategoryResponse(BaseModel):
    category_id: str
    category_name: str
    description: str | None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
