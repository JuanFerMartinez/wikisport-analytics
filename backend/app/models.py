from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class AnalyticsEventModel:
    """Placeholder model for future SQLAlchemy migration."""

    event_type: str
    timestamp: datetime
    page_url: Optional[str] = None
    path: Optional[str] = None
    session_id: Optional[str] = None
    referrer: Optional[str] = None
    user_agent: Optional[str] = None
    element_text: Optional[str] = None
    element_id: Optional[str] = None
    target_url: Optional[str] = None
    sponsor_name: Optional[str] = None
    scroll_depth: Optional[int] = None
    duration_seconds: Optional[int] = None
    form_id: Optional[str] = None
