from celery.schedules import crontab

CELERY_BEAT_SCHEDULE = {
    'my_task_every_3_minutes': {
        'task': 'sales.tasks.my_task',  # replace with your task path
        'schedule': crontab(minute='*/3'),  # runs every 3 minutes
        'args': (),  # optional, any arguments to pass
    },
}
