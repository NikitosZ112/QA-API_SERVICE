from typing import List
from datetime import datetime
from pydantic import BaseModel, Field, validator
from schemas.answers import AnswerResponse

class QuestionBase(BaseModel):
    text: str = Field(..., min_length=1, max_length=5000)

    @validator("text")
    def clean_text(cls, v):
        v = v.strip()
        if not v:
            raise ValueError("Текст вопроса не может быть пустым")
        return v

class QuestionCreate(QuestionBase):
    pass

class QuestionResponse(QuestionBase):
    id: int
    created_at: datetime

    class Config:
        orm_mode = True

class QuestionWithAnswers(QuestionResponse):
    answers: List[AnswerResponse] = []
