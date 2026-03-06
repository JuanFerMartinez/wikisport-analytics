from functools import lru_cache
from typing import List

from pydantic import BaseModel


class Settings(BaseModel):
    app_name: str = "WikiSport Analytics API"
    app_version: str = "0.1.0"
    allowed_origins: List[str] = [
        "http://127.0.0.1:5500",
        "http://localhost:5500",
        "http://127.0.0.1:5501",
        "http://localhost:5501",
        "https://wikisportco.com",
        "https://www.wikisportco.com",
    ]


@lru_cache
def get_settings() -> Settings:
    return Settings()
