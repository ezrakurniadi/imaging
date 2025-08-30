from fastapi import APIRouter
from app.api.routes import documents, analysis

api_router = APIRouter()
api_router.include_router(documents.router)
api_router.include_router(analysis.router)