from celery import Celery
from .config import settings

celery = Celery(
    "worker",
    broker=settings.CELERY_BROKER_URL,
)

celery.conf.beat_schedule = {
    "fetch-prices-every-minute": {
        "task": "app.tasks.fetch_and_store_prices",
        "schedule": 60.0,
    },
}
celery.conf.timezone = "UTC"

# Импортируем задачи для регистрации
celery.autodiscover_tasks(['app'])
