from exception.custom_exceptions import NotFoundError
from module.user.user_const import UserRole, UserStatus
from module.user.user_model import User
from module.user.user_repository import UserRepository
from module.user.user_schema import UserCreateInternalSchema, UserCreateSchema, UserUpdateSchema


class UserService:
    def __init__(self, user_repository: UserRepository):
        self.user_repository = user_repository

    async def get_users(self) -> list[User]:
        return await self.user_repository.get_users()

    async def find_user(self, user_id: int) -> User | None:
        user = await self.user_repository.find_user(user_id)
        if user is None:
            raise NotFoundError("No user found")
        return user

    async def create_user(self, user: UserCreateSchema) -> User:
        # if the default role and status is always the same, you can set it in the model itself
        # NEVER STORE THE PASSWORD IN PLAIN TEXT, ALWAYS HASH IT!!!
        create_user_payload: UserCreateInternalSchema = UserCreateInternalSchema(
            **user.model_dump(), role=UserRole.USER, status=UserStatus.UNVERIFIED
        )
        return await self.user_repository.create_user(create_user_payload)

    async def update_user(self, user_id: int, user: UserUpdateSchema) -> User:
        await self.find_user(user_id)
        return await self.user_repository.update_user(user_id, user)

    async def remove_user(self, user_id: int) -> None:
        await self.find_user(user_id)
        return await self.user_repository.remove_user(user_id)
