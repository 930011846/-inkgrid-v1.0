from celery import Celery
from inkgrid_api.core.config import CELERY_BROKER_URL, CELERY_RESULT_BACKEND

celery_app = Celery("inkgrid", broker=CELERY_BROKER_URL, backend=CELERY_RESULT_BACKEND)
celery_app.conf.update(
    task_serializer="json", result_serializer="json",
    accept_content=["json"], task_track_started=True,
)
