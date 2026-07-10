from fastapi import APIRouter

from app.api.v1 import auth, datasets, profiles

api_router = APIRouter(prefix="/api/v1")
api_router.include_router(auth.router)
api_router.include_router(profiles.router)
api_router.include_router(datasets.router)
