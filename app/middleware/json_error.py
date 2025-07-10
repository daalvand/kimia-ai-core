from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException
from starlette.middleware.base import BaseHTTPMiddleware

from app.exceptions.handlers import generic_exception_handler, http_exception_handler, validation_exception_handler


class JSONErrorMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request, call_next):
        try:
            response = await call_next(request)
            return response
        except RequestValidationError as exc:
            return await validation_exception_handler(request, exc)
        except HTTPException as exc:
            return await http_exception_handler(request, exc)
        except BaseException as exc:
            return await generic_exception_handler(request, exc)
