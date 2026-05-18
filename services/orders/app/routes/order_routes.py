from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..core.database import get_db
from ..schemas.order import OrderCreate, OrderStatusUpdate
from ..service.order_service import create_order
from ..core.auth import CurrentUser, get_current_user

from ..schemas.order import OrderResponse
from ..service.order_service import (
    create_order,
    get_my_orders,
    get_order_by_id,
    update_order_status,
)

from ..schemas.order import InternalOrderStatusUpdate
from ..service.order_service import internal_update_order_status


router = APIRouter(prefix="/orders", tags=["Orders"])


@router.post("")
def create_order_route(
    order_data: OrderCreate,
    db: Session = Depends(get_db),
    current_user: CurrentUser = Depends(get_current_user),
):
    return create_order(db, order_data, current_user)




@router.get("/me", response_model=list[OrderResponse])
def get_my_orders_route(
    skip: int = 0,
    limit: int = 10,
    db: Session = Depends(get_db),
    current_user: CurrentUser = Depends(get_current_user),

):
    return get_my_orders(db, current_user, skip, limit)


@router.get("/{order_id}", response_model=OrderResponse)
def get_order_route(
    order_id: int,
    db: Session = Depends(get_db),
    current_user: CurrentUser = Depends(get_current_user),
):
    return get_order_by_id(db, order_id, current_user)


@router.patch("/{order_id}/status", response_model=OrderResponse)
def update_status_route(
    order_id: int,
    #new_status: str,
    status_data: OrderStatusUpdate,
    db: Session = Depends(get_db),
    current_user: CurrentUser = Depends(get_current_user),
):
    return update_order_status(db, order_id, status_data.status, current_user)

@router.patch("/internal/orders/{order_id}/status")
def internal_update_status_route(
    order_id: int,
    status_data: InternalOrderStatusUpdate,
    db: Session = Depends(get_db),
):
    return internal_update_order_status(
        db,
        order_id,
        status_data.status,
    )