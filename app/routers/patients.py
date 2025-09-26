from fastapi import APIRouter, HTTPException
from typing import List
from ..repositories.base import BaseRepository
from ..config import settings
from ..utils.json_store import JsonStore
from motor.motor_asyncio import AsyncIOMotorClient
from app.schemas.patient import PatientBase  # 👈 import schema

router = APIRouter(prefix="/patients", tags=["Patients"])

# MongoDB client
client = AsyncIOMotorClient(settings.MONGO_URL)
db = client[settings.DB_NAME]

# JSON store
json_store = JsonStore("data/patients.json")

# Repository
patient_repo = BaseRepository(db, "patients", json_store)


@router.post("/", response_model=dict)
async def create_patient(payload: PatientBase):
    return await patient_repo.create(payload.dict())


@router.get("/{id}", response_model=dict)
async def get_patient(id: str):
    patient = await patient_repo.get(id)
    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")
    return patient


@router.get("/", response_model=List[dict])
async def list_patients(skip: int = 0, limit: int = 50):
    return await patient_repo.list(skip, limit)


@router.put("/{id}", response_model=dict)
async def update_patient(id: str, payload: PatientBase):
    patient = await patient_repo.update(id, payload.dict())
    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")
    return patient


@router.delete("/{id}", response_model=dict)
async def delete_patient(id: str):
    result = await patient_repo.delete(id)
    return {"deleted": "Patient deleted successfully"}
