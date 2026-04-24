from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from module.user.user_model import User
from module.user.user_schema import UserCreateInternalSchema, UserCreateSchema, UserUpdateSchema


class UserRepository:
    def __init__(self, session: AsyncSession):
        self.session = session
        self.model = User

    async def get_users(self) -> list[User]:
        stmt = select(self.model)
        users = self.session.execute(stmt)
        return list(users.scalars().all())

    async def find_user(self, user_id: int) -> User | None:
        stmt = select(self.model).where(self.model.id == user_id)
        user = self.session.execute(stmt)
        return user.scalars().first()

    async def create_user(self, user: UserCreateInternalSchema) -> User:
        new_user = self.model(**user.model_dump())
        self.session.add(new_user)
        self.session.commit()
        self.session.refresh(new_user)
        return new_user

    async def update_user(self, user_id: int, user: UserUpdateSchema) -> User:
        user_to_update = await self.find_user(user_id)
        for key, value in user.model_dump(exclude_unset=True).items():
            setattr(user_to_update, key, value)
        self.session.commit()
        self.session.refresh(user_to_update)
        return user_to_update

    async def remove_user(self, user_id: int) -> None:
        user_to_remove = await self.find_user(user_id)
        self.session.delete(user_to_remove)
        self.session.commit()
