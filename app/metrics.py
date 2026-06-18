from prometheus_client import (
    Counter, Histogram, Gauge, Info,
    start_http_server
)

# HTTP metrics
http_requests_total = Counter(
    'http_requests_total',
    'Total HTTP requests',
    ['method', 'endpoint', 'status_code']
)
http_request_duration_seconds = Histogram(
    'http_request_duration_seconds',
    'HTTP request duration',
    ['method', 'endpoint'],
    buckets=[.005, .01, .025, .05, .1,
             .25, .5, 1, 2.5, 5, 10]
)
http_requests_in_flight = Gauge(
    'http_requests_in_flight',
    'HTTP requests currently in flight',
    ['method', 'endpoint']
)

# Checkout business metrics
checkout_orders_total = Counter(
    'checkout_orders_total',
    'Total orders placed',
    ['status']  # success/failed/validation_error
)
checkout_order_value_dollars = Histogram(
    'checkout_order_value_dollars',
    'Order value in dollars',
    ['status'],
    buckets=[5, 10, 25, 50, 100, 250, 500, 1000]
)
checkout_active_orders = Gauge(
    'checkout_active_orders',
    'Currently active orders being processed'
)
checkout_items_per_order = Histogram(
    'checkout_items_per_order',
    'Number of items per order',
    buckets=[1, 2, 3, 5, 10, 20, 50]
)

# Validation metrics
validation_errors_total = Counter(
    'validation_errors_total',
    'Total validation errors',
    ['endpoint', 'field', 'error_type']
)
schema_validation_duration_seconds = Histogram(
    'schema_validation_duration_seconds',
    'Schema validation duration',
    ['endpoint']
)
invalid_payload_size_bytes = Histogram(
    'invalid_payload_size_bytes',
    'Size of invalid payloads',
    buckets=[100, 500, 1000, 5000, 10000]
)

# Database metrics
db_queries_total = Counter(
    'db_queries_total',
    'Total DB queries',
    ['operation', 'table', 'status']
)
db_query_duration_seconds = Histogram(
    'db_query_duration_seconds',
    'DB query duration',
    ['operation', 'table'],
    buckets=[.001, .005, .01, .05, .1, .5, 1, 5]
)
db_connection_pool_size = Gauge(
    'db_connection_pool_size',
    'DB connection pool size',
    ['state']  # active/idle/overflow
)
db_errors_total = Counter(
    'db_errors_total',
    'Total DB errors',
    ['error_type']
)
db_connection_acquire_seconds = Histogram(
    'db_connection_acquire_seconds',
    'Time to acquire DB connection',
    buckets=[.001, .005, .01, .05, .1, .5]
)

# Payment metrics
payment_attempts_total = Counter(
    'payment_attempts_total',
    'Total payment attempts',
    ['status']  # success/failed/timeout/declined
)
payment_duration_seconds = Histogram(
    'payment_duration_seconds',
    'Payment processing duration',
    buckets=[.1, .25, .5, 1, 2, 5, 10]
)
payment_amount_dollars = Histogram(
    'payment_amount_dollars',
    'Payment amount in dollars',
    ['status'],
    buckets=[5, 10, 25, 50, 100, 250, 500, 1000]
)
payment_failures_total = Counter(
    'payment_failures_total',
    'Total payment failures',
    ['failure_reason']
)

# Service info
service_info = Info(
    'service',
    'Service information'
)
startup_timestamp_seconds = Gauge(
    'startup_timestamp_seconds',
    'Service startup timestamp'
)
