from celery import shared_task
import subprocess

@shared_task(bind=True, autoretry_for=(Exception,), retry_kwargs={"max_retries": 3})
def rebuild_etl_pipeline(self):
    process = subprocess.run(
        ["python", "manage.py", "run_etl"],
        capture_output=True,
        text=True
    )

    if process.returncode != 0:
        raise RuntimeError(process.stderr)

    return process.stdout
