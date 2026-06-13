from fastapi import FastAPI, Request
from app.database.connection import engine, Base
from app.routes import auth, services, health
from app.utils.logger import get_logger
from app.utils.metrics import increment_request_count

# Import models so SQLAlchemy knows about them before creating tables
from app.models import User, MonitoredService

logger = get_logger(__name__)

# Create all database tables on startup
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="CloudPulse Lite",
    description="Backend Health Monitoring Platform — REST API built with FastAPI and PostgreSQL",
    version="1.0.0",
)


# Middleware to count every incoming request
@app.middleware("http")
async def count_requests(request: Request, call_next):
    increment_request_count()
    response = await call_next(request)
    return response


# Register all route groups
app.include_router(health.router)
app.include_router(auth.router)
app.include_router(services.router)


@app.get("/")
def root():
    return {
        "message": "Welcome to CloudPulse Lite",
        "docs": "/docs",
        "health": "/health",
        "metrics": "/metrics",
    }
