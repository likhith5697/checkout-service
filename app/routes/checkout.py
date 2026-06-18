from fastapi import APIRouter, HTTPException
from app.models import CheckoutRequest
from app.metrics import (
    checkout_orders_total,
    checkout_order_value_dollars,
    checkout_active_orders,
    checkout_items_per_order,
    validation_errors_total,
    schema_validation_duration_seconds,
    payment_attempts_total,
    payment_failures_total,
    payment_duration_seconds,
    payment_amount_dollars,
    http_requests_total,
    http_request_duration_seconds,
    http_requests_in_flight
)
from app.database import create_order, get_user
from app.logger import logger
import time
import uuid
import random

router = APIRouter()


@router.post("/checkout")
async def checkout(request: CheckoutRequest):
    trace_id = str(uuid.uuid4())
    start = time.time()

    http_requests_in_flight.labels(
        method='POST',
        endpoint='/checkout'
    ).inc()

    try:
        logger.info(
            "Checkout request received",
            trace_id=trace_id,
            user_id=request.user_id,
            item_count=len(request.items)
        )

        # Validate user exists
        user = get_user(request.user_id)
        if not user:
            validation_errors_total.labels(
                endpoint='/checkout',
                field='user_id',
                error_type='user_not_found'
            ).inc()
            logger.warning(
                "User not found",
                trace_id=trace_id,
                user_id=request.user_id
            )
            checkout_orders_total.labels(
                status='failed').inc()
            raise HTTPException(
                status_code=404,
                detail=f"User {request.user_id} not found"
            )

        # Calculate total
        total = sum(
            item.quantity * item.unit_price
            for item in request.items
        )

        # Track items per order
        checkout_items_per_order.observe(
            len(request.items))

        # Simulate payment processing
        checkout_active_orders.inc()
        payment_start = time.time()

        # Simulate occasional payment failures
        if random.random() < 0.05:
            payment_failures_total.labels(
                failure_reason='card_declined'
            ).inc()
            payment_attempts_total.labels(
                status='declined').inc()
            checkout_active_orders.dec()
            checkout_orders_total.labels(
                status='failed').inc()
            logger.error(
                "Payment declined",
                trace_id=trace_id,
                amount=total
            )
            raise HTTPException(
                status_code=402,
                detail="Payment declined"
            )

        # Process payment
        payment_time = random.uniform(0.1, 0.8)
        time.sleep(payment_time)

        payment_duration_seconds.observe(
            time.time() - payment_start)
        payment_attempts_total.labels(
            status='success').inc()
        payment_amount_dollars.labels(
            status='success').observe(total)

        # Create order
        order = create_order({
            "user_id": request.user_id,
            "items": [
                item.dict()
                for item in request.items
            ],
            "total": total,
            "shipping_address":
                request.shipping_address,
            "payment_method":
                request.payment_method
        })

        checkout_active_orders.dec()
        checkout_orders_total.labels(
            status='success').inc()
        checkout_order_value_dollars.labels(
            status='success').observe(total)

        duration = time.time() - start
        http_request_duration_seconds.labels(
            method='POST',
            endpoint='/checkout'
        ).observe(duration)
        http_requests_total.labels(
            method='POST',
            endpoint='/checkout',
            status_code='200'
        ).inc()

        logger.info(
            "Order created successfully",
            trace_id=trace_id,
            order_id=order['order_id'],
            total=total,
            duration=duration
        )

        return {
            "order_id": order['order_id'],
            "status": "success",
            "total": total,
            "trace_id": trace_id
        }

    except HTTPException:
        http_requests_total.labels(
            method='POST',
            endpoint='/checkout',
            status_code='4xx'
        ).inc()
        raise

    except Exception as e:
        http_requests_total.labels(
            method='POST',
            endpoint='/checkout',
            status_code='500'
        ).inc()
        logger.error(
            "Checkout failed",
            trace_id=trace_id,
            error=str(e)
        )
        raise HTTPException(
            status_code=500,
            detail="Internal server error"
        )

    finally:
        http_requests_in_flight.labels(
            method='POST',
            endpoint='/checkout'
        ).dec()
