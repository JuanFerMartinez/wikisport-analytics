from __future__ import annotations

from dataclasses import dataclass
from typing import Optional


@dataclass
class DatabaseConfig:
    """Placeholder configuration for future PostgreSQL integration."""

    url: Optional[str] = None


def get_database_config() -> DatabaseConfig:
    return DatabaseConfig()
