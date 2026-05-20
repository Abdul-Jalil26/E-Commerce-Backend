
import json
from pydantic_settings import BaseSettings, SettingsConfigDict
import secrets
from typing import Any, Dict, List, Optional, Union
from pydantic import AnyHttpUrl, EmailStr, HttpUrl, PostgresDsn, validator
from functools import lru_cache
from dotenv import load_dotenv

load_dotenv()


class Settings(BaseSettings):
    API_V1_STR: str = "/v1"
    SECRET_KEY: str = secrets.token_urlsafe(32)
  
    BACKEND_CORS_ORIGINS: List[AnyHttpUrl] = []

    @validator("BACKEND_CORS_ORIGINS", pre=True)
    def assemble_cors_origins(cls, v: Union[str, List[str]]) -> List[AnyHttpUrl]:
        if isinstance(v, str):
            v = v.strip()
            if v.startswith("["):
                # Parse JSON string
                try:
                    origins = json.loads(v)
                except json.JSONDecodeError:
                    raise ValueError(f"Invalid JSON for BACKEND_CORS_ORIGINS: {v}")
                if not isinstance(origins, list):
                    raise ValueError(f"BACKEND_CORS_ORIGINS JSON must be a list: {v}")
                return origins
            else:
                # Comma-separated string
                return [i.strip() for i in v.split(",") if i.strip()]
        elif isinstance(v, list):
            return v
        raise ValueError(f"Invalid type for BACKEND_CORS_ORIGINS: {type(v)}")

    PROJECT_NAME: str
    POSTGRES_SERVER: str
    POSTGRES_USER: str
    POSTGRES_PASSWORD: str
    POSTGRES_DB: str
    SQLALCHEMY_DATABASE_URI: str

    FIRST_SUPERUSER: str
    FIRST_SUPERUSER_EMAIL: EmailStr
    FIRST_SUPERUSER_PASSWORD: str
    FIRST_SUPERUSER_FirstName: str
    FIRST_SUPERUSER_LastName: str

    PGADMIN_DEFAULT_EMAIL: EmailStr
    PGADMIN_DEFAULT_PASSWORD: str



    IS_DEV: bool = True

    # Mailtrap SMTP configuration
    SMTP_SERVER: Optional[str] = None
    SMTP_PORT: Optional[int] = None
    SMTP_USER: Optional[str] = None
    SMTP_PASSWORD: Optional[str] = None
    FRONTEND_URL: Optional[str] = None
    model_config = SettingsConfigDict(env_file=".env")


@lru_cache
def get_settings():
    load_dotenv(override=True)
    return Settings()


settings = get_settings()

import logging
logger = logging.getLogger(__name__)
logger.debug("✓ BACKEND_CORS_ORIGINS loaded: %s", settings.BACKEND_CORS_ORIGINS)