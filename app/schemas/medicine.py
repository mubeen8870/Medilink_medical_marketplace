from pydantic import BaseModel
from typing import Optional

class MedicineBase(BaseModel):
    name: str
    manufacturer: str
    price: float
    stock: int
    description: Optional[str] = None

    class Config:
        json_schema_extra = {
            "example": {
                "name": "Paracetamol",
                "manufacturer": "Cipla",
                "price": 25.50,
                "stock": 120,
                "description": "Used for fever and pain relief"
            }
        }
