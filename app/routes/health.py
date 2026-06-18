from fastapi import APIRouter
from prometheus_client import (
    generate_latest, CONTENT_TYPE_LATEST)
from fastapi.responses import Response
import time

router = APIRouter()

START_TIME = time.time()


@router.get("/health")
async def health():
    return {
        "status": "healthy",
        "service": "checkout-service",
        "version": "1.0.0",
        "environment": "production"
    }


@router.get("/ready")
async def ready():
    return {
        "status": "ready",
        "uptime_seconds": time.time() - START_TIME
    }


@router.get("/metrics")
async def metrics():
    return Response(
        content=generate_latest(),
        media_type=CONTENT_TYPE_LATEST
    )
