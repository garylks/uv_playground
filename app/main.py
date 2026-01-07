from typing import Literal

from pydantic_settings import BaseSettings, SettingsConfigDict

from contextlib import asynccontextmanager
from typing import AsyncGenerator
from fastapi import FastAPI

from loguru import logger

__version__ = "0.0.1"

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_nested_delimiter="__", env_file=".env")

    log_level: Literal["TRACE", "DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]
    timezone: str = "Asia/Hong_Kong"

settings = Settings()  # type: ignore


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    try:
        yield
    finally:
        # clean up
        logger.info("Shutting down GPS Gateway application.")


async def health_check() -> dict[str, str]:
    return {"status": "ok"}


def app_factory() -> FastAPI:
    app = FastAPI(
        title="GPS Gateway",
        description="A gateway for gps pushing data to the data pipeline",
        version=__version__,
        lifespan=lifespan,  # type: ignore
    )

    # add route
    app.add_api_route("/health", health_check, methods=["GET"])

    return app
