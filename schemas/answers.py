from datetime import datetime
from pydantic import BaseModel, Field, validator

class AnswerBase(BaseModel):
    user_id: str = Field(..., min_length=1, max_length=255)
    text: str = Field(..., min_length=1, max_length=5000)

    @validator("text")
    def clean_text(cls, v):
        v = v.strip()
        if not v:
            raise ValueError("Текст ответа не может быть пустым")
        return v

    @validator("user_id")
    def clean_user_id(cls, v):
        v = v.strip()
        if not v:
            raise ValueError("ID пользователя не может быть пустым")
        return v

class AnswerCreate(AnswerBase):
    pass

class AnswerResponse(AnswerBase):
    id: int
    question_id: int
    created_at: datetime

    class Config:
        orm_mode = True
