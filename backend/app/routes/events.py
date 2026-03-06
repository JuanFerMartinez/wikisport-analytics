from fastapi import APIRouter, Request

from app.schemas import EventCreate, EventStored
from app.services.event_service import create_event

router = APIRouter(tags=["events"])


@router.post("/events", response_model=EventStored, status_code=201)
def ingest_event(payload: EventCreate, request: Request) -> EventStored:
    user_agent = request.headers.get("user-agent")
    return create_event(payload=payload, request_user_agent=user_agent)
