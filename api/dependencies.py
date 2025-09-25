from typing import AsyncGenerator
from core.database import get_async_session
from fastapi import Depends

async def get_db() -> AsyncGenerator:
    async for session in get_async_session():
        yield session
