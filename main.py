from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from core.config import settings
from api.v1.api import api_router
from core.logging_config import setup_logging

setup_logging()

app = FastAPI(
    title=settings.project_name, version=settings.version, debug=settings.debug,
    description="API Service for questions and answers."
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(api_router, prefix=settings.api_v1_str)
