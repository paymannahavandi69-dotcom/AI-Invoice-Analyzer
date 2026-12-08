import os
from celery import Celery

redis_url = os.getenv("REDIS_URL")

if redis_url:
    broker = redis_url
    backend = redis_url
else:
    base_dir = os.path.abspath('.')
    db_path = os.path.join(base_dir, 'celery_broker.sqlite')
    result_db_path = os.path.join(base_dir, 'celery_results.sqlite')
    broker = f"sqla+sqlite:///{db_path}"
    backend = f"db+sqlite:///{result_db_path}"

celery_app = Celery(
    "worker",
    broker=broker,
    backend=backend
)

celery_app.conf.update(
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezone="UTC",
    enable_utc=True,
    task_track_started=True,
    task_time_limit=600
)

from app.crew_builder import build_crew

@celery_app.task(name="run_crew_task")
def run_crew_task(image_url: str, question: str):
    return build_crew(image_url, question)
