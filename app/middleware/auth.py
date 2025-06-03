from functools import wraps
from flask import request
from flask_smorest import abort, Blueprint

from config import Config


def apply_auth_to_path(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        api_key = request.headers.get("X-API-KEY")
        if not api_key or api_key != Config.SECRET_KEY:
            abort(401, message="Invalid API key")
        return func(*args, **kwargs)

    return wrapper


def apply_auth_to_bp(bp: Blueprint):
    @bp.before_request
    def check_api_key():
        key = request.headers.get("X-API-KEY")
        if not key or key != Config.SECRET_KEY:
            abort(401, message="Invalid or Missing API key")
