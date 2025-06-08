from fastapi import Request, HTTPException
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from app.models.common import ErrorResponse


async def validation_exception_handler(request: Request, exc: RequestValidationError):
    errs: dict[str, list[str]] = {}
    for e in exc.errors():
        field = e["loc"][-1]
        errs.setdefault(field, []).append(e["msg"])
    payload = ErrorResponse(message="Validation error", errors=errs, code=422).model_dump()
    return JSONResponse(status_code=422, content=payload)


async def http_exception_handler(request: Request, exc: HTTPException):
    payload = ErrorResponse(message=exc.detail, errors={}, code=exc.status_code).model_dump()
    return JSONResponse(status_code=exc.status_code, content=payload)


async def generic_exception_handler(request: Request, exc: Exception):
    payload = ErrorResponse(message="Internal server error", errors={}, code=500).model_dump()
    return JSONResponse(status_code=500, content=payload)


def register_exception_handlers(app):
    app.add_exception_handler(RequestValidationError, validation_exception_handler)
    app.add_exception_handler(HTTPException, http_exception_handler)
    app.add_exception_handler(Exception, generic_exception_handler)
