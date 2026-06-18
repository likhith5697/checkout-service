from pydantic import BaseModel, validator
from typing import List, Optional
import re


class OrderItem(BaseModel):
    product_id: str
    quantity: int
    unit_price: float

    @validator('product_id')
    def validate_product_id(cls, v):
        # This regex intentionally strict
        # causes validation errors for demo
        if not re.match(r'^PROD-[A-Z0-9]{6}$', v):
            raise ValueError(
                f'product_id must match '
                f'^PROD-[A-Z0-9]{{6}}$'
            )
        return v

    @validator('quantity')
    def validate_quantity(cls, v):
        if v <= 0:
            raise ValueError(
                'quantity must be positive')
        return v


class CheckoutRequest(BaseModel):
    user_id: str
    items: List[OrderItem]
    shipping_address: str
    payment_method: str = "card"
    coupon_code: Optional[str] = None


class PaymentRequest(BaseModel):
    order_id: str
    amount: float
    payment_method: str
    card_last_four: Optional[str] = None


class Order(BaseModel):
    order_id: str
    user_id: str
    items: List[OrderItem]
    total: float
    status: str
    created_at: str
