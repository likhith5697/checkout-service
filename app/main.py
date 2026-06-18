from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from app.routes import checkout, orders, health
from app.metrics import service_info, startup_timestamp_seconds
from app.logger import logger
import time

app = FastAPI(
    title="Checkout Service",
    description="E-commerce checkout microservice",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

app.include_router(health.router)
app.include_router(
    checkout.router, tags=["checkout"])
app.include_router(
    orders.router, tags=["orders"])


@app.on_event("startup")
async def startup():
    startup_timestamp_seconds.set(time.time())
    service_info.info({
        "version": "1.0.0",
        "environment": "production",
        "python_version": "3.11"
    })
    logger.info("Checkout service started")
