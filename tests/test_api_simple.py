import pytest
from httpx import AsyncClient
from main import app

@pytest.mark.anyio
async def test_get_questions():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        response = await ac.get("/api/v1/questions/")
    assert response.status_code == 200

@pytest.mark.anyio
async def test_get_answers():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        response = await ac.get("/api/v1/questions/1/answers/")
    assert response.status_code in (200, 404)  # 404 если нет вопроса с id=1
