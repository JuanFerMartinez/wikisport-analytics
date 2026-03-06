from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class EventBase(BaseModel):
    event_type: str = Field(..., min_length=1)
    page_url: Optional[str] = None
    path: Optional[str] = None
    session_id: Optional[str] = None
    referrer: Optional[str] = None
    referrer_source: Optional[str] = None
    user_agent: Optional[str] = None
    device_type: Optional[str] = None
    utm_source: Optional[str] = None
    utm_medium: Optional[str] = None
    utm_campaign: Optional[str] = None
    utm_term: Optional[str] = None
    utm_content: Optional[str] = None
    element_text: Optional[str] = None
    element_id: Optional[str] = None
    element_tag: Optional[str] = None
    element_classes: Optional[str] = None
    target_url: Optional[str] = None
    sponsor_name: Optional[str] = None
    scroll_depth: Optional[int] = Field(None, ge=0, le=100)
    duration_seconds: Optional[int] = Field(None, ge=0)
    form_id: Optional[str] = None
    timestamp: Optional[datetime] = None


class EventCreate(EventBase):
    pass


class EventStored(EventBase):
    timestamp: datetime

    model_config = ConfigDict(from_attributes=True)


class SummaryMetrics(BaseModel):
    total_events: int
    total_pageviews: int
    total_sponsor_clicks: int
    total_newsletter_submits: int


class PageMetric(BaseModel):
    page_url: str
    views: int


class EventTypeMetric(BaseModel):
    event_type: str
    count: int


class ReferrerMetric(BaseModel):
    referrer_source: str
    count: int


class DeviceMetric(BaseModel):
    device_type: str
    count: int


class UtmMetric(BaseModel):
    utm_source: str
    utm_medium: str
    utm_campaign: str
    count: int


class ScrollDepthMetric(BaseModel):
    depth_bucket: int
    count: int


class TopClickMetric(BaseModel):
    element_identifier: str
    count: int


class SponsorMetric(BaseModel):
    sponsor_name: str
    sponsor_clicks: int
    sponsor_ctr: float


class SessionsSummary(BaseModel):
    total_sessions: int
    average_events_per_session: float
    average_pageviews_per_session: float
    average_session_duration_seconds: float
    bounce_rate: float
