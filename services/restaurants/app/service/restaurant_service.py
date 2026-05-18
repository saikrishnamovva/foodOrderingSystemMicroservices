from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from ..models.restaurant import Restaurant
from ..schemas.restaurant import RestaurantCreate, RestaurantUpdate
from ..core.auth import CurrentUser

def create_restaurant(
    db: Session,
    restaurant_data: RestaurantCreate,
    current_user: CurrentUser,
) -> Restaurant:
    if current_user.role != "RESTAURANT_OWNER":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only restaurant owners can create restaurants",
        )

    restaurant = Restaurant(
        owner_id=current_user.id,
        name=restaurant_data.name,
        description=restaurant_data.description,
        address=restaurant_data.address,
        phone=restaurant_data.phone,
    )

    db.add(restaurant)
    db.commit()
    db.refresh(restaurant)

    return restaurant


def get_restaurants(db: Session, skip: int = 0, limit: int = 10) -> list[Restaurant]:
    return db.query(Restaurant).filter(Restaurant.is_active == True).offset(skip).limit(limit).all()


def get_restaurant_by_id(db: Session, restaurant_id: int) -> Restaurant:
    restaurant = (
        db.query(Restaurant)
        .filter(Restaurant.id == restaurant_id, Restaurant.is_active == True)
        .first()
    )

    if not restaurant:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Restaurant not found",
        )

    return restaurant


def update_restaurant(
    db: Session,
    restaurant_id: int,
    restaurant_data: RestaurantUpdate,
    current_user: CurrentUser,
) -> Restaurant:
    restaurant = db.query(Restaurant).filter(Restaurant.id == restaurant_id).first()

    if not restaurant:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Restaurant not found",
        )

    if restaurant.owner_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You can only update your own restaurant",
        )

    update_data = restaurant_data.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(restaurant, field, value)

    db.commit()
    db.refresh(restaurant)

    return restaurant


def delete_restaurant(
    db: Session,
    restaurant_id: int,
    current_user: CurrentUser,
) -> dict:
    restaurant = db.query(Restaurant).filter(Restaurant.id == restaurant_id).first()

    if not restaurant:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Restaurant not found",
        )

    if restaurant.owner_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You can only delete your own restaurant",
        )

    restaurant.is_active = False
    db.commit()

    return {"message": "Restaurant deleted successfully"}