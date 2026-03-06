from datetime import datetime, timezone

from app.schemas import EventCreate, EventStored
from app.storage import event_store


def create_event(payload: EventCreate, request_user_agent: str | None = None) -> EventStored:
    event_data = payload.model_dump()

    if not event_data.get("timestamp"):
        event_data["timestamp"] = datetime.now(timezone.utc)

    if not event_data.get("user_agent") and request_user_agent:
        event_data["user_agent"] = request_user_agent

    stored_event = EventStored(**event_data)
    event_store.add_event(stored_event)
    return stored_event
