from collections import Counter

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
from app.storage import event_store


def get_summary_metrics() -> SummaryMetrics:
    events = event_store.list_events()

    return SummaryMetrics(
        total_events=len(events),
        total_pageviews=sum(1 for event in events if event.event_type == "pageview"),
        total_sponsor_clicks=sum(1 for event in events if event.event_type == "sponsor_click"),
        total_newsletter_submits=sum(1 for event in events if event.event_type == "newsletter_submit"),
    )


def get_pages_metrics() -> list[PageMetric]:
    events = event_store.list_events()
    pageview_urls = [event.page_url for event in events if event.event_type == "pageview" and event.page_url]
    counter = Counter(pageview_urls)
    return [PageMetric(page_url=page_url, views=views) for page_url, views in counter.most_common()]


def get_event_type_metrics() -> list[EventTypeMetric]:
    events = event_store.list_events()
    counter = Counter(event.event_type for event in events)
    return [EventTypeMetric(event_type=event_type, count=count) for event_type, count in counter.most_common()]


def get_referrer_metrics() -> list[ReferrerMetric]:
    events = event_store.list_events()
    counter = Counter()
    for event in events:
        source = event.referrer_source or "direct_or_unknown"
        counter[source] += 1
    return [ReferrerMetric(referrer_source=source, count=count) for source, count in counter.most_common()]


def get_device_metrics() -> list[DeviceMetric]:
    events = event_store.list_events()
    counter = Counter()
    for event in events:
        device = event.device_type or "unknown"
        counter[device] += 1
    return [DeviceMetric(device_type=device, count=count) for device, count in counter.most_common()]


def get_utm_metrics() -> list[UtmMetric]:
    events = event_store.list_events()
    counter = Counter()
    for event in events:
        source = event.utm_source or "(none)"
        medium = event.utm_medium or "(none)"
        campaign = event.utm_campaign or "(none)"
        counter[(source, medium, campaign)] += 1

    return [
        UtmMetric(utm_source=source, utm_medium=medium, utm_campaign=campaign, count=count)
        for (source, medium, campaign), count in counter.most_common()
    ]


def _scroll_bucket(depth: int) -> int | None:
    if depth >= 100:
        return 100
    if depth >= 75:
        return 75
    if depth >= 50:
        return 50
    if depth >= 25:
        return 25
    return None


def get_scroll_metrics() -> list[ScrollDepthMetric]:
    events = event_store.list_events()
    counter = Counter({25: 0, 50: 0, 75: 0, 100: 0})

    for event in events:
        if event.event_type != "scroll_depth" or event.scroll_depth is None:
            continue
        bucket = _scroll_bucket(event.scroll_depth)
        if bucket is not None:
            counter[bucket] += 1

    return [
        ScrollDepthMetric(depth_bucket=depth_bucket, count=counter[depth_bucket])
        for depth_bucket in [25, 50, 75, 100]
    ]


def _best_click_identifier(event) -> str:
    return (
        event.element_id
        or event.element_text
        or event.target_url
        or event.element_tag
        or event.element_classes
        or "unknown_click_target"
    )


def get_top_clicks_metrics() -> list[TopClickMetric]:
    events = event_store.list_events()
    counter = Counter()
    click_types = {"link_click", "button_click", "sponsor_click"}

    for event in events:
        if event.event_type in click_types:
            counter[_best_click_identifier(event)] += 1

    return [
        TopClickMetric(element_identifier=identifier, count=count)
        for identifier, count in counter.most_common(10)
    ]


def get_sponsors_metrics() -> list[SponsorMetric]:
    events = event_store.list_events()
    total_pageviews = sum(1 for event in events if event.event_type == "pageview")
    sponsor_counter = Counter(
        event.sponsor_name for event in events if event.event_type == "sponsor_click" and event.sponsor_name
    )

    return [
        SponsorMetric(
            sponsor_name=sponsor_name,
            sponsor_clicks=clicks,
            sponsor_ctr=round((clicks / total_pageviews) * 100, 2) if total_pageviews > 0 else 0.0,
        )
        for sponsor_name, clicks in sponsor_counter.most_common()
    ]


def get_sessions_summary_metrics() -> SessionsSummary:
    events = event_store.list_events()
    if not events:
        return SessionsSummary(
            total_sessions=0,
            average_events_per_session=0.0,
            average_pageviews_per_session=0.0,
            average_session_duration_seconds=0.0,
            bounce_rate=0.0,
        )

    sessions: dict[str, list] = {}
    for event in events:
        session_id = event.session_id or "unknown_session"
        sessions.setdefault(session_id, []).append(event)

    total_sessions = len(sessions)
    total_events = len(events)
    total_pageviews = sum(1 for event in events if event.event_type == "pageview")

    durations = []
    bounced_sessions = 0
    for session_events in sessions.values():
        pageviews_in_session = sum(1 for event in session_events if event.event_type == "pageview")
        if pageviews_in_session == 1:
            bounced_sessions += 1

        session_duration = sum(
            event.duration_seconds or 0 for event in session_events if event.event_type == "time_on_page"
        )
        if session_duration > 0:
            durations.append(session_duration)

    average_session_duration = (sum(durations) / len(durations)) if durations else 0.0

    return SessionsSummary(
        total_sessions=total_sessions,
        average_events_per_session=round(total_events / total_sessions, 2),
        average_pageviews_per_session=round(total_pageviews / total_sessions, 2),
        average_session_duration_seconds=round(average_session_duration, 2),
        bounce_rate=round((bounced_sessions / total_sessions) * 100, 2),
    )
