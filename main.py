from urllib.parse import urlparse

import uvicorn
from fastapi import FastAPI

from app.exceptions.handlers import http_exception_handler
from app.middleware.json_error import JSONErrorMiddleware
from app.routers.commands import router as commands_router
from app.routers.brand_models import router as brand_models_router
from app.routers.contents import router as contents_router
from app.routers.document_to_text import router as document_to_text_router
from app.web.home import router as home_router
from config import Config

settings = Config()

app = FastAPI(
    title=settings.API_TITLE,
    version=settings.API_VERSION,
    openapi_url=f"{settings.OPENAPI_URL_PREFIX}/openapi.json",
    docs_url=settings.OPENAPI_SWAGGER_UI_PATH,
    debug=settings.DEBUG,
    root_path="",
    exception_handlers={404: http_exception_handler},
)

app.add_middleware(JSONErrorMiddleware)  # type: ignore

app.include_router(brand_models_router, prefix="/api/v1")
app.include_router(contents_router, prefix="/api/v1")
app.include_router(commands_router, prefix="/api/v1")
app.include_router(document_to_text_router, prefix="/api/v1")
app.include_router(home_router)

if __name__ == "__main__":
    parsed_url = urlparse(settings.BASE_URL)
    host = parsed_url.hostname
    port = parsed_url.port

    uvicorn.run("main:app", host=host, port=port, reload=settings.DEBUG)
