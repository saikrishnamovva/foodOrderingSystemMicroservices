from pydantic import BaseModel
from shared.enums import NotificationType

class NotificationResponse(BaseModel):
    id: int
    user_id: int
    type: NotificationType
    message: str
    is_read: bool

    class Config:
        from_attributes = True