from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import get_settings
from app.routes.events import router as events_router
from app.routes.metrics import router as metrics_router

settings = get_settings()

app = FastAPI(title=settings.app_name, version=settings.app_version)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(events_router)
app.include_router(metrics_router)


@app.get("/")
def read_root() -> dict[str, str]:
    return {
        "message": "WikiSport Analytics API is running",
        "version": settings.app_version,
    }
