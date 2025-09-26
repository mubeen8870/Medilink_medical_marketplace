from fastapi import FastAPI
from app.routers import doctors, medicines, patients 

# Create FastAPI app
app = FastAPI(
    title="MediLink Medical Marketplace",
    description="API for managing doctors, medicines, patients, and health data",
    version="1.0.0"
)

# Register Routers
app.include_router(doctors.router)
app.include_router(medicines.router)
app.include_router(patients.router)

# Root endpoint
@app.get("/")
def root():
    return {"message": "Welcome to MediLink Medical Marketplace API"}
