from fastapi import APIRouter
from app.api.v1.architecture.routes import router as architecture_router

api_router = APIRouter()

api_router.include_router(architecture_router)