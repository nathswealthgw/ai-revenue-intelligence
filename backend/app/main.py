from fastapi import FastAPI
from prometheus_fastapi_instrumentator import Instrumentator

from app.api.auth import router as auth_router
from app.api.health import router as health_router
from app.api.predictions import router as prediction_router
from app.core.config import get_settings
from app.core.logging import configure_logging
from app.infrastructure.database import Base, engine

settings = get_settings()
configure_logging(settings.log_level)

app = FastAPI(title=settings.app_name)
app.include_router(health_router)
app.include_router(auth_router, prefix="/api/v1")
app.include_router(prediction_router, prefix="/api/v1")

Instrumentator().instrument(app).expose(app)


@app.on_event("startup")
def startup() -> None:
    Base.metadata.create_all(bind=engine)
