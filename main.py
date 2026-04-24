from fastapi import FastAPI

from config import get_settings
from database.custom_base_model import Base
from database.database import engine
from exception.exception_handler import register_exception_handlers
from middleware import register_middlewares
from module.user import user_router

# on a real app use alembic for database migrations, but for simplicity, we will create the tables on startup
Base.metadata.create_all(bind=engine)
settings = get_settings()
# setup logging
app = FastAPI(title=settings.APP_NAME, version=settings.APP_VERSION)
app.include_router(user_router.router)
register_middlewares(app, settings)
register_exception_handlers(app)
