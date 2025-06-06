# config.py

import os
from pathlib import Path
from dotenv import load_dotenv

basedir = Path(__file__).resolve().parent
load_dotenv(basedir / ".env")


class Config:
    BASE_URL = os.getenv("BASE_URL")
    SECRET_KEY = os.getenv("SECRET_KEY")
    DEBUG = os.getenv("DEBUG", "false").lower() == "true"
    SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_URL")
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    ROOT_PATH = basedir
    STORAGE_PATH = ROOT_PATH / "storage"
    DOCUMENT_PATH = ROOT_PATH / "documents"

    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
    OPENROUTER_ENDPOINT = os.getenv("OPENROUTER_ENDPOINT")
    MODEL_NAME = os.getenv("MODEL_NAME")

    CHROMA_USE_HTTP = os.getenv("CHROMA_USE_HTTP", "false").lower() == "true"
    CHROMA_PERSIST_DIR = ROOT_PATH / os.getenv("CHROMA_PERSIST_DIR")
    CHROMA_COLLECTION_NAME = os.getenv("CHROMA_COLLECTION_NAME")
    CHROMA_URL = os.getenv("CHROMA_URL")
    CHROMA_API_KEY = os.getenv("CHROMA_API_KEY")

    API_TITLE = os.getenv("API_TITLE")
    API_VERSION = "1.0"
    OPENAPI_VERSION = "3.0.3"
    OPENAPI_URL_PREFIX = ""
    OPENAPI_SWAGGER_UI_PATH = "/docs"
    OPENAPI_SWAGGER_UI_URL = "https://cdnjs.cloudflare.com/ajax/libs/swagger-ui/4.11.1/"

    CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", 500))
    CHUNK_OVERLAP = int(os.getenv("CHUNK_OVERLAP", 100))
    EMBEDDING_MODEL = os.getenv(
        "EMBEDDING_MODEL", "sentence-transformers/all-MiniLM-L6-v2"
    )

    MAX_DOWNLOAD_SIZE = int(os.getenv("MAX_DOWNLOAD_SIZE", 100 * 1024 * 1024))
    DOWNLOAD_TIMEOUT = float(os.getenv("DOWNLOAD_TIMEOUT", 20.0))
    DOWNLOAD_CONNECT_TIMEOUT = float(os.getenv("DOWNLOAD_CONNECT_TIMEOUT", 20.0))
