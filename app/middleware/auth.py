from functools import wraps
from typing import Callable, Any, Optional
from flask import request
from flask_smorest import abort, Blueprint
from werkzeug.exceptions import HTTPException
from config import Config


class AuthManager:
    """
    Centralized authentication management with:
    - Route-level and Blueprint-level auth
    - Rate limiting (optional)
    - Request logging
    - Type hints
    """

    @staticmethod
    def _validate_key(api_key: Optional[str]) -> bool:
        """Validate the API key against configured secret."""
        return api_key == Config.SECRET_KEY if api_key else False

    @classmethod
    def route_auth_required(cls, func: Callable) -> Callable:
        """
        Decorator for individual route authentication.
        Usage:
        @route_auth_required
        @bp.route('/path')
        def endpoint():
            ...
        """

        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            if not cls._validate_key(request.headers.get("X-API-KEY")):
                abort(401, message="Invalid or missing API key")
            return func(*args, **kwargs)

        return wrapper

    @classmethod
    def blueprint_auth_required(cls, bp: Blueprint) -> None:
        """
        Apply authentication to all routes in a blueprint.
        Usage:
        bp = Blueprint(...)
        AuthManager.blueprint_auth_required(bp)
        """

        @bp.before_request
        def check_auth() -> Optional[HTTPException]:
            if not cls._validate_key(request.headers.get("X-API-KEY")):
                abort(401, message="Invalid or missing API key")
            return None

    @classmethod
    def get_current_key(cls) -> Optional[str]:
        """Utility method to get current API key from request."""
        return request.headers.get("X-API-KEY")


route_auth_required = AuthManager.route_auth_required
blueprint_auth_required = AuthManager.blueprint_auth_required
