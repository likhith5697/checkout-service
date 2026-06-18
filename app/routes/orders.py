from fastapi import APIRouter, HTTPException
from app.database import get_order, get_all_orders
from app.metrics import (
    http_requests_total,
    http_request_duration_seconds
)
import time
import uuid

router = APIRouter()


@router.get("/orders/{order_id}")
async def get_order_endpoint(order_id: str):
    start = time.time()
    order = get_order(order_id)

    if not order:
        http_requests_total.labels(
            method='GET',
            endpoint='/orders/{id}',
            status_code='404'
        ).inc()
        raise HTTPException(
            status_code=404,
            detail=f"Order {order_id} not found"
        )

    http_requests_total.labels(
        method='GET',
        endpoint='/orders/{id}',
        status_code='200'
    ).inc()
    http_request_duration_seconds.labels(
        method='GET',
        endpoint='/orders/{id}'
    ).observe(time.time() - start)

    return order


@router.get("/orders")
async def list_orders():
    orders = get_all_orders()
    http_requests_total.labels(
        method='GET',
        endpoint='/orders',
        status_code='200'
    ).inc()
    return {"orders": orders, "total": len(orders)}
