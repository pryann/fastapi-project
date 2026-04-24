from pydantic import BaseModel

from module.user.user_const import UserRole, UserStatus


# best to separate this too an auth module
class UserCreateSchema(BaseModel):
    email: str
    password: str
    newsletter_subscribed: bool
    terms_accepted: bool
    last_name: str | None = None
    first_name: str | None = None


class UserCreateInternalSchema(UserCreateSchema):
    role: UserRole
    status: UserStatus


class UserUpdateSchema(BaseModel):
    first_name: str | None = None
    last_name: str | None = None
    newsletter_subscribed: bool | None = None


class UserResponseSchema(BaseModel):
    id: int
    email: str
    first_name: str | None = None
    last_name: str | None = None
    newsletter_subscribed: bool
    role: UserRole

    class Config:
        from_attributes = True


# ---------------------------------------------------


# use in the auth module
class UpdatePasswordSchema(BaseModel):
    old_password: str
    new_password: str


# use only with auth role
class ChangeUserRoleSchema(BaseModel):
    role: UserRole


# you can enable this for users to change their email
# most casese this affect multiple things
class ChangeEmailSchema(BaseModel):
    email: str
