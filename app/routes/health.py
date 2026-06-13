from fastapi import APIRouter
from app.utils.metrics import get_metrics

router = APIRouter(tags=["Health & Metrics"])


@router.get("/health")
def health_check():
    """Simple health check endpoint. Returns 200 if app is running."""
    return {"status": "healthy", "message": "CloudPulse Lite is running"}


@router.get("/metrics")
def metrics():
    """
    Returns basic application metrics:
    - Total API requests received
    - Application uptime in seconds
    - Application health status
    """
    return get_metrics()
