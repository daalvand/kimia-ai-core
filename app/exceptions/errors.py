from flask_smorest import Api

from app.utils.response import error_response

api = Api()


class APIError(Exception):
    default_status_code = 400

    def __init__(self, message, errors=None, code=None, status_code=None):
        super().__init__(message)
        self.message = message[0] if isinstance(message, list) else message
        self.status_code = status_code or self.default_status_code
        self.code = code
        self.errors = errors or {}

    def to_response(self):
        return error_response(
            message=self.message,
            errors=self.errors,
            code=self.code,
            http_status_code=self.status_code
        )


class BadRequestError(APIError):
    default_status_code = 400


class UnauthorizedError(APIError):
    default_status_code = 401


class ForbiddenError(APIError):
    default_status_code = 403


class NotFoundError(APIError):
    default_status_code = 404


class ConflictError(APIError):
    default_status_code = 409


class UnprocessableEntityError(APIError):
    default_status_code = 422


class FileNotExistsError(NotFoundError):
    def __init__(self, message="File Not found", errors=None):
        super().__init__(message, errors=errors)
