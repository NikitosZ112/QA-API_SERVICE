from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from api.dependencies import get_async_session
from models.questions import Answer, Question
from schemas.answers import AnswerCreate, AnswerResponse

router = APIRouter(prefix="/questions", tags=["answers"])

@router.post("/{question_id}/answers/", response_model=AnswerResponse, status_code=status.HTTP_201_CREATED)
async def create_answer(question_id: int, answer: AnswerCreate, db: AsyncSession = Depends(get_async_session)):
    result = await db.execute(select(Question).where(Question.id == question_id))
    question = result.scalar_one_or_none()
    if question is None:
        raise HTTPException(status_code=404, detail="Вопрос не найден")

    db_answer = Answer(question_id=question_id, user_id=answer.user_id, text=answer.text)
    db.add(db_answer)
    await db.commit()
    await db.refresh(db_answer)
    return db_answer

@router.get("/{question_id}/answers/", response_model=List[AnswerResponse])
async def read_answers(question_id: int, db: AsyncSession = Depends(get_async_session)):
    result = await db.execute(select(Answer).where(Answer.question_id == question_id))
    answers = result.scalars().all()
    return answers

@router.get("/answers/{answer_id}", response_model=AnswerResponse)
async def read_answer(answer_id: int, db: AsyncSession = Depends(get_async_session)):
    result = await db.execute(select(Answer).where(Answer.id == answer_id))
    answer = result.scalar_one_or_none()
    if answer is None:
        raise HTTPException(status_code=404, detail="Ответ не найден")
    return answer

@router.delete("/answers/{answer_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_answer(answer_id: int, db: AsyncSession = Depends(get_async_session)):
    result = await db.execute(select(Answer).where(Answer.id == answer_id))
    answer = result.scalar_one_or_none()
    if answer is None:
        raise HTTPException(status_code=404, detail="Ответ не найден")
    await db.delete(answer)
    await db.commit()
