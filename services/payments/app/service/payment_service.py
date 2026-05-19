import uuid
import httpx
from fastapi import HTTPException
from sqlalchemy.orm import Session

#from ..service import create_notification
#from ..models.payment import Order
from ..models.payment import Payment
from ..schemas.payment import PaymentCreate
#from app.modules.users.models import User
#from ..core.auth import CurrentUser
from ..core.auth import CurrentUser, get_current_user
from shared.enums import PaymentStatus, OrderStatus

from ..core.config import settings

#from app.core.logging import logger

def process_payment(
    db: Session,
    payment_data: PaymentCreate,
    current_user: CurrentUser,
):
    existing_payment = (
        db.query(Payment)
        .filter(Payment.order_id == payment_data.order_id)
        .first()
    )

    if existing_payment:
        raise HTTPException(
            status_code=400,
            detail="Payment already exists for this order",
        )

    payment_status = (
        PaymentStatus.FAILED.value
        if payment_data.payment_method.lower() == "fail"
        else PaymentStatus.SUCCESS.value
    )

    payment = Payment(
        customer_id=current_user.id,
        order_id=payment_data.order_id,
        amount=payment_data.amount,
        payment_method=payment_data.payment_method,
        status=payment_status,
        transaction_id=(
            str(uuid.uuid4())
            if payment_status == PaymentStatus.SUCCESS.value
            else None
        ),
    )

    db.add(payment)
    db.commit()
    db.refresh(payment)

    order_status = (
        OrderStatus.CONFIRMED.value
        if payment_status == PaymentStatus.SUCCESS.value
        else OrderStatus.PAYMENT_FAILED.value
    )

    order_service_url = (
    f"{settings.ORDERS_SERVICE_URL}"
    f"/internal/orders/{payment_data.order_id}/status"
    )

    try:
        response = httpx.patch(
            order_service_url,
            json={"status": order_status},
        )

        if response.status_code != 200:
            raise HTTPException(
                status_code=500,
                detail="Failed to update order status",
            )

    except httpx.RequestError:
        raise HTTPException(
            status_code=503,
            detail="Order service unavailable",
        )

    return payment


def get_payment(
    db: Session,
    payment_id: int,
    current_user: CurrentUser,
):
    payment = db.query(Payment).filter(Payment.id == payment_id).first()

    if not payment:
        raise HTTPException(status_code=404, detail="Payment not found")
    
    if payment.customer_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized")


    return payment
