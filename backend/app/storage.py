from __future__ import annotations

from threading import Lock
from typing import List

from app.schemas import EventStored


class InMemoryEventStore:
    """Thread-safe in-memory event store for MVP usage."""

    def __init__(self) -> None:
        self._events: List[EventStored] = []
        self._lock = Lock()

    def add_event(self, event: EventStored) -> None:
        with self._lock:
            self._events.append(event)

    def list_events(self) -> List[EventStored]:
        with self._lock:
            return list(self._events)


event_store = InMemoryEventStore()
