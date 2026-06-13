import time

# Simple in-memory metrics store
# In production you would use Prometheus or a proper metrics system
_start_time = time.time()
_request_count = 0


def increment_request_count():
    global _request_count
    _request_count += 1


def get_metrics() -> dict:
    uptime_seconds = round(time.time() - _start_time, 2)
    return {
        "total_requests": _request_count,
        "uptime_seconds": uptime_seconds,
        "status": "healthy",
    }
