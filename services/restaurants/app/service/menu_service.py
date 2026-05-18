from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from decimal import Decimal

from ..models.menu_item import MenuItem
from ..schemas.menu_item import MenuItemCreate, MenuItemUpdate
from ..models.restaurant import Restaurant
from ..core.auth import CurrentUser

def verify_restaurant_owner(db: Session, restaurant_id: int, current_user: CurrentUser):
    restaurant = db.query(Restaurant).filter(Restaurant.id == restaurant_id).first()

    if not restaurant:
        raise HTTPException(status_code=404, detail="Restaurant not found")

    if restaurant.owner_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You can only manage menu items for your own restaurant",
        )

    return restaurant


def create_menu_item(
    db: Session,
    restaurant_id: int,
    item_data: MenuItemCreate,
    current_user: CurrentUser,
):
    verify_restaurant_owner(db, restaurant_id, current_user)

    item = MenuItem(
        restaurant_id=restaurant_id,
        name=item_data.name,
        description=item_data.description,
        price=item_data.price,
        is_available=item_data.is_available,
    )

    db.add(item)
    db.commit()
    db.refresh(item)
    return item


def get_menu_items(db: Session, restaurant_id: int, skip: int = 0, limit: int = 10):
    return (
        db.query(MenuItem)
        .filter(
            MenuItem.restaurant_id == restaurant_id,
            MenuItem.is_available == True,
        )
        .offset(skip)
        .limit(limit)
        .all()
    )


def update_menu_item(
    db: Session,
    menu_item_id: int,
    item_data: MenuItemUpdate,
    current_user: CurrentUser,
):
    item = db.query(MenuItem).filter(MenuItem.id == menu_item_id).first()

    if not item:
        raise HTTPException(status_code=404, detail="Menu item not found")

    verify_restaurant_owner(db, item.restaurant_id, current_user)

    update_data = item_data.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(item, field, value)

    db.commit()
    db.refresh(item)
    return item


def delete_menu_item(db: Session, menu_item_id: int, current_user: CurrentUser):
    item = db.query(MenuItem).filter(MenuItem.id == menu_item_id).first()

    if not item:
        raise HTTPException(status_code=404, detail="Menu item not found")

    verify_restaurant_owner(db, item.restaurant_id, current_user)

    item.is_available = False
    db.commit()

    return {"message": "Menu item deleted successfully"}



def validate_menu_items(db: Session, validation_data):
    total_amount = Decimal("0.00")
    validated_items = []

    if not validation_data.items:
        raise HTTPException(status_code=400, detail="Order must contain at least one item")

    for item in validation_data.items:
        if item.quantity <= 0:
            raise HTTPException(status_code=400, detail="Quantity must be greater than zero")

        menu_item = (
            db.query(MenuItem)
            .filter(
                MenuItem.id == item.menu_item_id,
                MenuItem.is_available == True,
            )
            .first()
        )

        if not menu_item:
            raise HTTPException(status_code=404, detail="Menu item not found")

        if menu_item.restaurant_id != validation_data.restaurant_id:
            raise HTTPException(
                status_code=400,
                detail="All items must belong to the same restaurant",
            )

        subtotal = menu_item.price * item.quantity
        total_amount += subtotal

        validated_items.append(
            {
                "menu_item_id": menu_item.id,
                "quantity": item.quantity,
                "unit_price": menu_item.price,
                "subtotal": subtotal,
            }
        )

    return {
        "valid": True,
        "total_amount": total_amount,
        "items": validated_items,
    }