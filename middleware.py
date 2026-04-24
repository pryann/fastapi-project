import logging
from time import time

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware

from config import Settings


# def setup_cors_middleware(app: FastAPI, allow_origins: list[str]) -> None:
#     app.add_middleware(
#         CORSMiddleware,
#         allow_origins=allow_origins,
#         allow_credentials=True,
#         allow_methods=["*"],
#         allow_headers=["*"],
#     )


def setup_request_log_middleware(app: FastAPI) -> None:
    @app.middleware("http")
    async def log_request(request: Request, call_next):
        start_time = time.time()
        response = await call_next(request)
        stop_time = time.time()
        duration = f"{(stop_time - start_time):.6f}s"

        request_info = f"{request.method} {request.url.path}"
        status_code = response.status_code
        client_host = request.client.host
        content_length = response.headers.get("content-length", "unknown")

        logger = logging.getLogger("request_logger")

        # use loguru or structlog or any other logging library to structure your logs, add more context, etc.
        # fmt: off
        logger.info(
            f"Request: {request_info} | " 
            f"Status: {status_code} | "
            f"Duration: {duration} | "
            f"Client: {client_host} | "
            f"Content-length: {content_length} "
            )
        return response


def register_middlewares(app: FastAPI, settings: Settings):
    # you can split here or in the Settings class, but for simplicity, we will split it here
    # setup class based middlewares
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.CORS_WHITELIST.split(","),
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # you can separate to a function if you have more middlewares
    # setup_cors_middleware(app, settings.CORS_WHITELIST.split(","))

    # setup function based middlewares
    setup_request_log_middleware(app)
