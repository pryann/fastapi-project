from fastapi import APIRouter, Depends

from module.user.user_dependency import get_user_service
from module.user.user_schema import UserCreateSchema, UserResponseSchema, UserUpdateSchema
from module.user.user_service import UserService


router = APIRouter(prefix="/api/users", tags=["User"])

UserServiceDependency = Depends(get_user_service)


@router.get("/", response_model=list[UserResponseSchema])
async def get_users(user_service: UserService = UserServiceDependency):
    return await user_service.get_users()


@router.get("/{user_id}", response_model=UserResponseSchema)
async def find_user(user_id: int, user_service: UserService = UserServiceDependency):
    return await user_service.find_user(user_id)


@router.post("/", status_code=201, response_model=UserResponseSchema)
async def create_user(user: UserCreateSchema, user_service: UserService = UserServiceDependency):
    return await user_service.create_user(user)


@router.patch("/{user_id}", response_model=UserResponseSchema)
async def update_user(user_id: int, user: UserUpdateSchema, user_service: UserService = UserServiceDependency):
    return await user_service.update_user(user_id, user)


@router.delete("/{user_id}", status_code=204)
async def remove_user(user_id: int, user_service: UserService = UserServiceDependency):
    await user_service.remove_user(user_id)
    return
