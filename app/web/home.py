from fastapi import APIRouter, Depends
from fastapi.responses import RedirectResponse
from config import Config


def get_settings() -> Config:
    return Config()


router = APIRouter()


@router.get("/", include_in_schema=False)
def read_root():
    return RedirectResponse(url="/docs")


@router.get("/health", tags=["health"])
def health_check(cfg: Config = Depends(get_settings)):
    """
    Simple health check endpoint.
    Returns status plus some key config flags.
    """
    return {
        "status": "ok",
        "debug": cfg.DEBUG,
        "database_configured": bool(cfg.SQLALCHEMY_DATABASE_URI),
    }
