from decimal import Decimal
from pydantic import BaseModel
from shared.enums import PaymentStatus

class PaymentCreate(BaseModel):
    order_id: int
    amount: Decimal
    payment_method: str


class PaymentResponse(BaseModel):
    id: int
    order_id: int
    amount: Decimal
    status: PaymentStatus
    payment_method: str
    transaction_id: str | None

    class Config:
        from_attributes = True