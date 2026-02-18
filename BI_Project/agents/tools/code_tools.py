from langchain.tools import tool
from celery import current_app

@tool
def trigger_pipeline():
    """
    Trigger the ETL pipeline rebuild task.
    """
    try:
        from agents.tasks import rebuild_etl_pipeline
        task = rebuild_etl_pipeline.delay()
        return f"Pipeline rebuild triggered with task ID: {task.id}"
    except Exception as e:
        raise ValueError(f"Failed to trigger pipeline: {str(e)}")
