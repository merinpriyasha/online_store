from dataclasses import dataclass
from datetime import datetime

@dataclass
class Customer:
    customer_id: str
    full_name: str
    email: str
    contact_number: str
    delivery_address: str
    created_at: datetime
