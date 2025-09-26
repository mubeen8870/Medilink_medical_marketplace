from pydantic import BaseModel, EmailStr
from typing import Optional

class PatientBase(BaseModel):
    name: str
    age: int
    gender: str
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    address: Optional[str] = None

    class Config:
        json_schema_extra = {
            "example": {
                "name": "Alice Smith",
                "age": 29,
                "gender": "Female",
                "email": "alice.smith@example.com",
                "phone": "+91-9876543210",
                "address": "123, MG Road, Bangalore"
            }
        }
