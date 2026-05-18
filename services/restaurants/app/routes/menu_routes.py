from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..core.database import get_db
from ..schemas.menu_item import (
    MenuItemCreate,
    MenuItemResponse,
    MenuItemUpdate,
    MenuValidationRequest,
    MenuValidationResponse,
)
from ..service.menu_service import (
    create_menu_item,
    delete_menu_item,
    get_menu_items,
    update_menu_item,
    validate_menu_items,
)
from ..core.auth import CurrentUser, get_current_user


router = APIRouter(tags=["Menu Items"])


@router.post(
    "/restaurants/{restaurant_id}/menu-items",
    response_model=MenuItemResponse,
)
def create_menu_item_route(
    restaurant_id: int,
    item_data: MenuItemCreate,
    db: Session = Depends(get_db),
    current_user: CurrentUser = Depends(get_current_user),
):
    return create_menu_item(db, restaurant_id, item_data, current_user)


@router.get(
    "/restaurants/{restaurant_id}/menu-items",
    response_model=list[MenuItemResponse],
)
def get_menu_items_route(
    restaurant_id: int,
    skip: int = 0,
    limit: int = 10,
    db: Session = Depends(get_db),
):
    return get_menu_items(db, restaurant_id, skip, limit)


@router.put("/menu-items/{menu_item_id}", response_model=MenuItemResponse)
def update_menu_item_route(
    menu_item_id: int,
    item_data: MenuItemUpdate,
    db: Session = Depends(get_db),
    current_user: CurrentUser = Depends(get_current_user),
):
    return update_menu_item(db, menu_item_id, item_data, current_user)


@router.delete("/menu-items/{menu_item_id}")
def delete_menu_item_route(
    menu_item_id: int,
    db: Session = Depends(get_db),
    current_user: CurrentUser = Depends(get_current_user),
):
    return delete_menu_item(db, menu_item_id, current_user)


@router.post(
    "/internal/menu-items/validate",
    response_model=MenuValidationResponse,
)
def validate_menu_items_route(
    validation_data: MenuValidationRequest,
    db: Session = Depends(get_db),
):
    return validate_menu_items(db, validation_data)