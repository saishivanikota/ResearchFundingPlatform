from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.v1.router import api_router
from app.core.config import settings

app = FastAPI(
    title="Research Funding & Innovation Platform",
    description="Backend API for the Research Funding & Innovation Platform",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(api_router)


@app.get("/")
def read_root():
    return {
        "status": "success",
        "message": "Welcome to Research Funding & Innovation Platform 🚀",
    }


@app.get("/health")
def health_check():
    return {"status": "ok"}
