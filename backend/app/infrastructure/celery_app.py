from celery import Celery

from app.core.config import get_settings

settings = get_settings()
celery_app = Celery("revenue_tasks", broker=settings.celery_broker_url, backend=settings.celery_result_backend)


@celery_app.task
def refresh_model_task() -> str:
    return "model refresh triggered"
