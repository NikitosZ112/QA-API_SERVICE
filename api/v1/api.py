from fastapi import APIRouter
from api.v1.endpoints import questions, answers

api_router = APIRouter()
api_router.include_router(questions.router)
api_router.include_router(answers.router)
