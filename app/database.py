import uuid
import random
import time
from datetime import datetime, timezone
from app.metrics import (
    db_queries_total,
    db_query_duration_seconds,
    db_connection_pool_size,
    db_errors_total,
    db_connection_acquire_seconds
)

# In-memory store (simulates real DB)
_orders = {}
_users = {
    "user_001": {"name": "John Doe",
                 "email": "john@example.com"},
    "user_002": {"name": "Jane Smith",
                 "email": "jane@example.com"},
    "user_003": {"name": "Bob Wilson",
                 "email": "bob@example.com"},
}

# Simulate connection pool
_pool_active = 0
_pool_idle = 5
_pool_max = 10


def _simulate_db_latency():
    """Simulate realistic DB latency"""
    # Occasionally slow (simulates real DB)
    if random.random() < 0.1:
        time.sleep(random.uniform(0.1, 0.5))
    else:
        time.sleep(random.uniform(0.001, 0.01))


def create_order(order_data: dict) -> dict:
    global _pool_active, _pool_idle

    start = time.time()
    acquire_start = time.time()

    # Simulate connection acquire
    time.sleep(random.uniform(0.001, 0.005))
    db_connection_acquire_seconds.observe(
        time.time() - acquire_start)

    _pool_active = min(_pool_active + 1, _pool_max)
    _pool_idle = max(_pool_idle - 1, 0)
    db_connection_pool_size.labels(
        state='active').set(_pool_active)
    db_connection_pool_size.labels(
        state='idle').set(_pool_idle)

    try:
        _simulate_db_latency()

        order_id = f"ORD-{uuid.uuid4().hex[:8].upper()}"
        order = {
            "order_id": order_id,
            "created_at": datetime.now(
                timezone.utc).isoformat(),
            **order_data,
            "status": "created"
        }
        _orders[order_id] = order

        db_queries_total.labels(
            operation='insert',
            table='orders',
            status='success'
        ).inc()
        db_query_duration_seconds.labels(
            operation='insert',
            table='orders'
        ).observe(time.time() - start)

        return order

    except Exception as e:
        db_errors_total.labels(
            error_type='insert_failed').inc()
        db_queries_total.labels(
            operation='insert',
            table='orders',
            status='error'
        ).inc()
        raise

    finally:
        _pool_active = max(_pool_active - 1, 0)
        _pool_idle = min(_pool_idle + 1, _pool_max)
        db_connection_pool_size.labels(
            state='active').set(_pool_active)
        db_connection_pool_size.labels(
            state='idle').set(_pool_idle)


def get_order(order_id: str) -> dict:
    start = time.time()
    _simulate_db_latency()

    order = _orders.get(order_id)
    status = 'success' if order else 'not_found'

    db_queries_total.labels(
        operation='select',
        table='orders',
        status=status
    ).inc()
    db_query_duration_seconds.labels(
        operation='select',
        table='orders'
    ).observe(time.time() - start)

    return order


def get_all_orders() -> list:
    return list(_orders.values())


def get_user(user_id: str) -> dict:
    return _users.get(user_id)
