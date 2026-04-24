from sqlalchemy import Boolean, Enum, String, null
from sqlalchemy.orm import Mapped, mapped_column

from database.custom_base_model import CustomBaseModel
from module.user.user_const import UserRole, UserStatus


class User(CustomBaseModel):
    __tablename__ = "User"

    email: Mapped[str] = mapped_column(String(191), unique=True, nullable=False)
    password: Mapped[str] = mapped_column(String(191), nullable=False)
    first_name: Mapped[str] = mapped_column(String(191), nullable=True)
    last_name: Mapped[str] = mapped_column(String(191), nullable=True)
    terms_accepted: Mapped[bool] = mapped_column(Boolean, nullable=False)
    newsletter_subscribed: Mapped[bool] = mapped_column(Boolean, nullable=False)
    role: Mapped[UserRole] = mapped_column(Enum(UserRole), nullable=False, default=UserRole.USER)
    status: Mapped[UserStatus] = mapped_column(Enum(UserStatus), nullable=False, default=UserStatus.UNVERIFIED)
