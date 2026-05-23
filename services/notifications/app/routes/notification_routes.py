from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..core.database import get_db
from ..schemas.notification import NotificationResponse
from ..service.notification_service import (
    get_my_notifications,
    mark_as_read,
)
#from ..models import User
from ..core.auth import get_current_user, CurrentUser


router = APIRouter(prefix="/notifications", tags=["Notifications"])


@router.get("/me", response_model=list[NotificationResponse])
def get_notifications(
    db: Session = Depends(get_db),
    current_user: CurrentUser = Depends(get_current_user),
):
    return get_my_notifications(db, current_user.id)


@router.patch("/{notification_id}/read")
def mark_notification_read(
    notification_id: int,
    db: Session = Depends(get_db),
    current_user: CurrentUser = Depends(get_current_user),
):
    return mark_as_read(db, notification_id, current_user.id)