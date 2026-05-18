from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..core.database import get_db
from ..schemas.restaurant import (
    RestaurantCreate,
    RestaurantResponse,
    RestaurantUpdate,
)
from ..service.restaurant_service import (
    create_restaurant,
    delete_restaurant,
    get_restaurant_by_id,
    get_restaurants,
    update_restaurant,
)
from ..core.auth import CurrentUser, get_current_user

router = APIRouter(prefix="/restaurants", tags=["Restaurants"])


@router.post("", response_model=RestaurantResponse)
def create_restaurant_route(
    restaurant_data: RestaurantCreate,
    db: Session = Depends(get_db),
    current_user: CurrentUser = Depends(get_current_user),
):
    return create_restaurant(db, restaurant_data, current_user)


@router.get("", response_model=list[RestaurantResponse])
def get_restaurants_route(skip: int = 0,
    limit: int = 10, db: Session = Depends(get_db)):
    return get_restaurants(db, skip, limit)


@router.get("/{restaurant_id}", response_model=RestaurantResponse)
def get_restaurant_route(
    restaurant_id: int,
    db: Session = Depends(get_db),
):
    return get_restaurant_by_id(db, restaurant_id)


@router.put("/{restaurant_id}", response_model=RestaurantResponse)
def update_restaurant_route(
    restaurant_id: int,
    restaurant_data: RestaurantUpdate,
    db: Session = Depends(get_db),
    current_user: CurrentUser = Depends(get_current_user),
):
    return update_restaurant(db, restaurant_id, restaurant_data, current_user)


@router.delete("/{restaurant_id}")
def delete_restaurant_route(
    restaurant_id: int,
    db: Session = Depends(get_db),
    current_user: CurrentUser = Depends(get_current_user),
):
    return delete_restaurant(db, restaurant_id, current_user)