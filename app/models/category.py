from dataclasses import dataclass
from datetime import datetime

@dataclass
class Category:
    category_id: int
    category_name: str
    description: str | None
    created_at: datetime
