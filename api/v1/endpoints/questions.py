from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.orm import selectinload
from api.dependencies import get_async_session
from models.questions import Question
from schemas.questions import QuestionCreate, QuestionResponse, QuestionWithAnswers
from schemas.answers import AnswerResponse

router = APIRouter(prefix="/questions", tags=["questions"])

@router.get("/", response_model=List[QuestionResponse])
async def read_questions(skip: int = 0, limit: int = 100, db: AsyncSession = Depends(get_async_session)):
    stmt = select(Question).offset(skip).limit(limit).order_by(Question.created_at.desc())
    result = await db.execute(stmt)
    questions = result.scalars().all()
    return questions


@router.get("/{question_id}/answers/", response_model=List[AnswerResponse])
async def read_answers(question_id: int, db: AsyncSession = Depends(get_async_session)):
    from models.questions import Answer
    stmt = select(Answer).where(Answer.question_id == question_id)
    result = await db.execute(stmt)
    answers = result.scalars().all()
    return answers

@router.post("/", response_model=QuestionResponse, status_code=status.HTTP_201_CREATED)
async def create_question(question: QuestionCreate, db: AsyncSession = Depends(get_async_session)):
    db_question = Question(text=question.text)
    db.add(db_question)
    await db.commit()
    await db.refresh(db_question)
    return db_question


@router.get("/{question_id}", response_model=QuestionWithAnswers)
async def read_question(question_id: int, db: AsyncSession = Depends(get_async_session)):
    stmt = select(Question).options(selectinload(Question.answers)).where(Question.id == question_id)
    result = await db.execute(stmt)
    question = result.scalar_one_or_none()
    if question is None:
        raise HTTPException(status_code=404, detail="Вопрос не найден")
    return question


@router.delete("/{question_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_question(question_id: int, db: AsyncSession = Depends(get_async_session)):
    stmt = select(Question).where(Question.id == question_id)
    result = await db.execute(stmt)
    question = result.scalar_one_or_none()
    if question is None:
        raise HTTPException(status_code=404, detail="Вопрос не найден")
    await db.delete(question)
    await db.commit()
