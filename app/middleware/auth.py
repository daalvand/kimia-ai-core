from flask_smorest import abort
from config import Config


def api_key_auth(headers):
    key = headers.get("X-API-KEY")
    if key != Config.SECRET_KEY:
        abort(401, message="Invalid API key")
