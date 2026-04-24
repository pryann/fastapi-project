from datetime import datetime
from uuid import UUID, uuid4
from humps import camel

from sqlalchemy import Uuid, DateTime, Integer, func
from sqlalchemy.orm import Mapped, mapped_column, registry


# def to_camel(string: str) -> str:
#     return camel.case(string)


mapper_registry = registry()
Base = mapper_registry.generate_base()


class CustomBaseModel(Base):
    __abstract__ = True

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    uuid: Mapped[UUID] = mapped_column(Uuid(as_uuid=True), unique=True, default=uuid4)
    created_at: Mapped[datetime] = mapped_column(DateTime, nullable=False, default=func.current_timestamp())
    updated_at: Mapped[datetime] = mapped_column(
        DateTime, nullable=False, default=func.current_timestamp(), onupdate=func.current_timestamp()
    )

    # use camel case alias in DB level OR Pydantic level
    class Config:
        alias_generator = camel.case
        allow_population_by_field_name = True
