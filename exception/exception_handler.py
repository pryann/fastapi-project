import logging

from fastapi import FastAPI
from fastapi.responses import JSONResponse

from exception.custom_exceptions import AlreadyExistsError, NotFoundError


def generate_response(status_code: int, message: str) -> JSONResponse:
    if status_code == 500:
        logging.error(f"Internale Server Error! message: {message}, status: {status_code}")
    return JSONResponse(
        status_code=status_code,
        content={
            "message": message,
            "detail": "An error occurred while processing your request." if status_code == 500 else None,
        },
    )


def register_exception_handlers(app: FastAPI) -> None:
    exception_handlers = {
        NotFoundError: 404,
        AlreadyExistsError: 409,
    }

    for exception_class, status_code in exception_handlers.items():
        # if you wan to extend the response object, pass the request object as well and use it in the lambda function
        app.add_exception_handler(
            exception_class, lambda request, exc, status_code=status_code: generate_response(status_code, str(exc))
        )

    # you can create an InterError class, but for simplicity, we will use a lambda function to handle all unhandled exceptions
    # a very simple version of a global exception handler, you can extend it to log the error, send notifications, etc.
    app.add_exception_handler(500, lambda request, exc: generate_response(500, "Internal Server Error"))
