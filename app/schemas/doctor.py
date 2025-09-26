from pydantic import BaseModel, EmailStr
from typing import Optional

class DoctorBase(BaseModel):
    name: str
    specialization: str
    email: EmailStr
    phone: Optional[str] = None

    class Config:
        json_schema_extra = {
            "example": {
                "id":"doc1",
                "name": "Dr. John Doe",
                "specialization": "Cardiologist",
                "email": "john.doe@example.com",
                "phone": "+91-9876543210"
            }
        }
