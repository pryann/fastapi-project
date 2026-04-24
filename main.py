from fastapi import FastAPI

from config import get_settings
from exception.exception_handler import register_exception_handlers
from middleware import register_middlewares

settings = get_settings()
# setup logging
app = FastAPI(title=settings.APP_NAME, version=settings.APP_VERSION)
# add routers
register_middlewares(app, settings)
register_exception_handlers(app)
