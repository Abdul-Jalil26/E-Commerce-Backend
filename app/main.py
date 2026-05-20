
from fastapi import FastAPI

from app.api.api_v1.api import api_router
from app.db.init_db import init_db
from app.core.config import settings

app = FastAPI(title="NovaCart — Full-Stack E-Commerce Platform")


@app.on_event("startup")
def on_startup() -> None:
	init_db()


app.include_router(api_router, prefix=settings.API_V1_STR)