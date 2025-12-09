from celery import Celery
from app.core.config import settings

celery = Celery(__name__)
celery.config_from_object(settings, namespace='CELERY')

@celery.task(bind=True)
def debug_task(self):
    print(f'Request: {self.request!r}')