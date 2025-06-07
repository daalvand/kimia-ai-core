from fastapi import HTTPException, Security
from fastapi.security.api_key import APIKeyHeader
from starlette.status import HTTP_401_UNAUTHORIZED
from typing import Optional
from config import Config

api_key_header = APIKeyHeader(name="X-API-KEY", auto_error=False)

def get_api_key(
    x_api_key: Optional[str] = Security(api_key_header)
) -> str:
    """
    FastAPI dependency to require a valid API key on every request.
    Raises 401 if missing/invalid.
    """
    token = x_api_key
    if token != Config.SECRET_KEY:
        raise HTTPException(
            status_code=HTTP_401_UNAUTHORIZED,
            detail="Invalid or missing API key",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return token
