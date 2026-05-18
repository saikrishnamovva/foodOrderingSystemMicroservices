from decimal import Decimal
from pydantic import BaseModel
from shared.enums import OrderStatus

class OrderItemCreate(BaseModel):
    menu_item_id: int
    quantity: int


class OrderCreate(BaseModel):
    restaurant_id: int
    items: list[OrderItemCreate]


class OrderItemResponse(BaseModel):
    menu_item_id: int
    quantity: int
    unit_price: Decimal
    subtotal: Decimal

    class Config:
        from_attributes = True


class OrderResponse(BaseModel):
    id: int
    restaurant_id: int
    status: str
    total_amount: Decimal
    items: list[OrderItemResponse]

    class Config:
        from_attributes = True

class OrderItemResponse(BaseModel):
    menu_item_id: int
    quantity: int
    unit_price: Decimal
    subtotal: Decimal

    class Config:
        from_attributes = True


class OrderResponse(BaseModel):
    id: int
    restaurant_id: int
    status: str
    total_amount: Decimal
    items: list[OrderItemResponse]

    class Config:
        from_attributes = True

class OrderStatusUpdate(BaseModel):
    status: OrderStatus


class InternalOrderStatusUpdate(BaseModel):
    status: str