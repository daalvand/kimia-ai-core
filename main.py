from urllib.parse import urlparse

import uvicorn
from fastapi import FastAPI

from app.exceptions.handlers import register_exception_handlers
from app.routers.commands import router as commands_router
from app.routers.ideas import router as ideas_router
from app.routers.bio import router as bio_router
from app.routers.captions import router as captions_router
from app.routers.taglines import router as taglines_router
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
)

register_exception_handlers(app)

app.include_router(home_router)

app.include_router(commands_router, prefix="/api/v1")
app.include_router(ideas_router, prefix="/api/v1")
app.include_router(bio_router, prefix="/api/v1")
app.include_router(captions_router, prefix="/api/v1")
app.include_router(taglines_router, prefix="/api/v1")

if __name__ == "__main__":
    parsed_url = urlparse(settings.BASE_URL)
    host = parsed_url.hostname
    port = parsed_url.port

    uvicorn.run("main:app", host=host, port=port, reload=settings.DEBUG)
