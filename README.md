# checkout-service

E-commerce checkout microservice for OpsDNA.

## Endpoints
- POST /checkout — place an order
- GET /orders/{id} — get order by ID
- GET /orders — list all orders
- GET /health — health check
- GET /ready — readiness check
- GET /metrics — Prometheus metrics

## Known Issues (tracked in Jira)
- SCRUM-6: Payment validation regex too strict
- SCRUM-7: Memory leak in order processor
- SCRUM-8: DB connection pool too small

## Open PRs
- fix/payment-validation — SCRUM-6
- fix/memory-leak — SCRUM-7
- fix/db-connection-pool — SCRUM-8

## Running locally
docker compose up
