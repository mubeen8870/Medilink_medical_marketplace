from fastapi import APIRouter, HTTPException
from typing import List
from ..repositories.base import BaseRepository
from ..config import settings
from ..utils.json_store import JsonStore
from motor.motor_asyncio import AsyncIOMotorClient
from app.schemas.medicine import MedicineBase  # 👈 import schema

router = APIRouter(prefix="/medicines", tags=["Medicines"])

# MongoDB client
client = AsyncIOMotorClient(settings.MONGO_URL)
db = client[settings.DB_NAME]

# JSON store
json_store = JsonStore("data/medicines.json")

# Repository
medicine_repo = BaseRepository(db, "medicines", json_store)


@router.post("/", response_model=dict)
async def create_medicine(payload: MedicineBase):
    return await medicine_repo.create(payload.dict())


@router.get("/{id}", response_model=dict)
async def get_medicine(id: str):
    medicine = await medicine_repo.get(id)
    if not medicine:
        raise HTTPException(status_code=404, detail="Medicine not found")
    return medicine


@router.get("/", response_model=List[dict])
async def list_medicines(skip: int = 0, limit: int = 50):
    return await medicine_repo.list(skip, limit)


@router.put("/{id}", response_model=dict)
async def update_medicine(id: str, payload: MedicineBase):
    medicine = await medicine_repo.update(id, payload.dict())
    if not medicine:
        raise HTTPException(status_code=404, detail="Medicine not found")
    return medicine


@router.delete("/{id}", response_model=dict)
async def delete_medicine(id: str):
    result = await medicine_repo.delete(id)
    return {"deleted": "Medicine deleted successfully"}
