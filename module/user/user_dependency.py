from fastapi import Depends

from database.database import get_session
from module.user.user_repository import UserRepository
from module.user.user_service import UserService
from sqlalchemy.ext.asyncio import AsyncSession


def get_user_service(session: AsyncSession = Depends(get_session)) -> UserService:
    user_repository = UserRepository(session)
    return UserService(user_repository)

