from fastapi import APIRouter, HTTPException
from typing import List
from ..repositories.base import BaseRepository
from ..config import settings
from ..utils.json_store import JsonStore
from motor.motor_asyncio import AsyncIOMotorClient
from app.schemas.doctor import DoctorBase  # 👈 import Pydantic model

router = APIRouter(prefix="/doctors", tags=["Doctors"])

# MongoDB client
client = AsyncIOMotorClient(settings.MONGO_URL)
db = client[settings.DB_NAME]

# JSON store
json_store = JsonStore("data/doctors.json")  # adjust path if needed

# Repository instance
doctor_repo = BaseRepository(db, "doctors", json_store)


@router.post("/", response_model=dict)
async def create_doctor(payload: DoctorBase):   # 👈 use DoctorBase instead of dict
    return await doctor_repo.create(payload.dict())


@router.get("/{id}", response_model=dict)
async def get_doctor(id: str):
    doctor = await doctor_repo.get(id)
    if not doctor:
        raise HTTPException(status_code=404, detail="Doctor not found")
    return doctor


@router.get("/", response_model=List[dict])
async def list_doctors(skip: int = 0, limit: int = 50):
    return await doctor_repo.list(skip, limit)


@router.put("/{id}", response_model=dict)
async def update_doctor(id: str, payload: DoctorBase):  # 👈 use model
    doctor = await doctor_repo.update(id, payload.dict())
    if not doctor:
        raise HTTPException(status_code=404, detail="Doctor not found")
    return doctor


@router.delete("/{id}", response_model=dict)
async def delete_doctor(id: str):
    result = await doctor_repo.delete(id)
    return {"deleted": "message deleted successfully"}
