from fastapi import APIRouter

from app.schemas import (
    DeviceMetric,
    EventTypeMetric,
    PageMetric,
    ReferrerMetric,
    ScrollDepthMetric,
    SessionsSummary,
    SponsorMetric,
    SummaryMetrics,
    TopClickMetric,
    UtmMetric,
)
from app.services.metrics_service import (
    get_device_metrics,
    get_event_type_metrics,
    get_pages_metrics,
    get_referrer_metrics,
    get_scroll_metrics,
    get_sessions_summary_metrics,
    get_sponsors_metrics,
    get_summary_metrics,
    get_top_clicks_metrics,
    get_utm_metrics,
)

router = APIRouter(prefix="/metrics", tags=["metrics"])


@router.get("/summary", response_model=SummaryMetrics)
def read_summary_metrics() -> SummaryMetrics:
    return get_summary_metrics()


@router.get("/pages", response_model=list[PageMetric])
def read_page_metrics() -> list[PageMetric]:
    return get_pages_metrics()


@router.get("/events", response_model=list[EventTypeMetric])
def read_event_metrics() -> list[EventTypeMetric]:
    return get_event_type_metrics()


@router.get("/referrers", response_model=list[ReferrerMetric])
def read_referrer_metrics() -> list[ReferrerMetric]:
    return get_referrer_metrics()


@router.get("/devices", response_model=list[DeviceMetric])
def read_device_metrics() -> list[DeviceMetric]:
    return get_device_metrics()


@router.get("/utm", response_model=list[UtmMetric])
def read_utm_metrics() -> list[UtmMetric]:
    return get_utm_metrics()


@router.get("/scroll", response_model=list[ScrollDepthMetric])
def read_scroll_metrics() -> list[ScrollDepthMetric]:
    return get_scroll_metrics()


@router.get("/top-clicks", response_model=list[TopClickMetric])
def read_top_clicks_metrics() -> list[TopClickMetric]:
    return get_top_clicks_metrics()


@router.get("/sponsors", response_model=list[SponsorMetric])
def read_sponsors_metrics() -> list[SponsorMetric]:
    return get_sponsors_metrics()


@router.get("/sessions", response_model=SessionsSummary)
def read_sessions_summary_metrics() -> SessionsSummary:
    return get_sessions_summary_metrics()
