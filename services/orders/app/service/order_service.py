from fastapi import HTTPException
from sqlalchemy.orm import Session

import httpx


#from ..models.order import MenuItem
from ..models.order import Order, OrderItem
from ..schemas.order import OrderCreate
from ..core.auth import CurrentUser
from sqlalchemy.orm import joinedload

#from ..service.order_service import create_notification

#from ..models.order import Restaurant

from shared.enums import OrderStatus, UserRole, NotificationType

from ..core.config import settings
#from ..core.logging import logger

def create_order(db: Session, order_data: OrderCreate, current_user: CurrentUser):

    restaurant_service_url = (
    f"{settings.RESTAURANTS_SERVICE_URL}"
    "/internal/menu-items/validate"
    )

    payload = {
        "restaurant_id": order_data.restaurant_id,
        "items": [
            {
                "menu_item_id": item.menu_item_id,
                "quantity": item.quantity,
            }
            for item in order_data.items
        ],
    }

    try:
        response = httpx.post(restaurant_service_url, json=payload)

        if response.status_code != 200:
            raise HTTPException(
                status_code=response.status_code,
                detail=response.json().get("detail", "Menu validation failed"),
            )

        validation_result = response.json()

    except httpx.RequestError:
        raise HTTPException(
            status_code=503,
            detail="Restaurant service unavailable",
        )
    

    order = Order(
    customer_id=current_user.id,
    restaurant_id=order_data.restaurant_id,
    total_amount=validation_result["total_amount"],
    status=OrderStatus.PENDING_PAYMENT.value,
    )

    db.add(order)
    db.commit()
    db.refresh(order)

    for item in validation_result["items"]:
        db.add(
            OrderItem(
                order_id=order.id,
                menu_item_id=item["menu_item_id"],
                quantity=item["quantity"],
                unit_price=item["unit_price"],
                subtotal=item["subtotal"],
            )
        )

    db.commit()


    return order






def get_my_orders(db: Session, current_user: CurrentUser, skip: int = 0,
    limit: int = 10,):
    return (
        db.query(Order)
        .options(joinedload(Order.items))
        .filter(Order.customer_id == current_user.id)
        .offset(skip)
        .limit(limit)
        .all()
    )


def get_order_by_id(db: Session, order_id: int, current_user: CurrentUser):
    order = (
        db.query(Order)
        .options(joinedload(Order.items))
        .filter(Order.id == order_id)
        .first()
    )

    

    # Allow only owner or customer
    if (
        current_user.id != order.customer_id
        and current_user.role != UserRole.RESTAURANT_OWNER
    ):
        raise HTTPException(status_code=403, detail="Not authorized")
    
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")

    return order

def update_order_status(
    db: Session,
    order_id: int,
    new_status: OrderStatus,
    current_user: CurrentUser,
):
    

    order = db.query(Order).filter(Order.id == order_id).first()

    if not order:
        raise HTTPException(status_code=404, detail="Order not found")


    VALID_TRANSITIONS = {
    OrderStatus.PENDING_PAYMENT: [],
    OrderStatus.CONFIRMED: [OrderStatus.PREPARING],
    OrderStatus.PREPARING: [OrderStatus.OUT_FOR_DELIVERY],
    OrderStatus.OUT_FOR_DELIVERY: [OrderStatus.DELIVERED],
    OrderStatus.DELIVERED: [],
    OrderStatus.PAYMENT_FAILED: [],
    OrderStatus.CANCELLED: [],
    }

    if new_status not in VALID_TRANSITIONS.get(order.status, []):
        raise HTTPException(
            status_code=400,
            detail=f"Invalid transition from {order.status} to {new_status}",
    )

    # restaurant = (
    #     db.query(Restaurant)
    #     .filter(Restaurant.id == order.restaurant_id)
    #     .first()
    # )

    # if not restaurant or restaurant.owner_id != current_user.id:
    #     raise HTTPException(status_code=403, detail="Not allowed")

    # Only restaurant owner should update
    # if current_user.role != "RESTAURANT_OWNER":
    #     raise HTTPException(status_code=403, detail="Not allowed")
    if current_user.role != UserRole.RESTAURANT_OWNER.value:
        raise HTTPException(status_code=403, detail="Not allowed")
    order.status = new_status.value
    db.commit()
    db.refresh(order)
#     create_notification(
#     db,
#     order.customer_id,
#     "ORDER_STATUS",
#     f"Order {order.id} updated to {order.status}",
# )
    return order

def internal_update_order_status(
    db: Session,
    order_id: int,
    status: str,
):
    order = db.query(Order).filter(Order.id == order_id).first()

    if not order:
        raise HTTPException(status_code=404, detail="Order not found")

    order.status = status

    db.commit()
    db.refresh(order)

    return order
