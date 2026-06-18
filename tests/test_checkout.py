"""
These tests are intentionally failing to
simulate a real project with broken CI.
This drives the GitHub Agent demo story.
"""
import pytest


def test_payment_validation_fix():
    """
    This test fails because the payment
    validation fix in PR fix/payment-validation
    has not been merged yet.
    """
    # Simulating the bug that SCRUM-6 tracks
    product_id = "PROD-ABC123"
    import re
    # Bug: old regex is too strict
    old_regex = r'^PROD-[A-Z0-9]{6}$'
    new_regex = r'^PROD-[A-Z0-9]{4,8}$'

    # This passes with new regex but fails with old
    assert re.match(new_regex, "PROD-AB12"), \
        "Short product IDs should be valid"

    # This FAILS — old regex is still in production
    assert re.match(old_regex, "PROD-AB12"), \
        "FAILS: old regex too strict — PR not merged"


def test_memory_leak_fix():
    """
    Fails because memory leak fix not merged.
    """
    order_processor_memory_mb = 450
    max_acceptable_mb = 256
    assert order_processor_memory_mb <= max_acceptable_mb, \
        f"FAILS: Memory usage {order_processor_memory_mb}MB " \
        f"exceeds limit {max_acceptable_mb}MB " \
        f"— fix/memory-leak PR not merged yet"


def test_db_connection_pool():
    """
    Fails because DB pool fix not merged.
    """
    current_pool_size = 5
    required_pool_size = 20
    assert current_pool_size >= required_pool_size, \
        f"FAILS: DB pool {current_pool_size} " \
        f"below required {required_pool_size} " \
        f"— fix/db-connection-pool PR not merged"
