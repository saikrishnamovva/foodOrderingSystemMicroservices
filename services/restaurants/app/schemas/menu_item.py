from decimal import Decimal

from pydantic import BaseModel


class MenuItemCreate(BaseModel):
    name: str
    description: str | None = None
    price: Decimal
    is_available: bool = True


class MenuItemUpdate(BaseModel):
    name: str | None = None
    description: str | None = None
    price: Decimal | None = None
    is_available: bool | None = None


class MenuItemResponse(BaseModel):
    id: int
    restaurant_id: int
    name: str
    description: str | None
    price: Decimal
    is_available: bool

    class Config:
        from_attributes = True



################################


class MenuValidationItemRequest(BaseModel):
    menu_item_id: int
    quantity: int


class MenuValidationRequest(BaseModel):
    restaurant_id: int
    items: list[MenuValidationItemRequest]


class MenuValidationItemResponse(BaseModel):
    menu_item_id: int
    quantity: int
    unit_price: Decimal
    subtotal: Decimal


class MenuValidationResponse(BaseModel):
    valid: bool
    total_amount: Decimal
    items: list[MenuValidationItemResponse]