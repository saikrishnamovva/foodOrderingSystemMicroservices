from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..core.database import get_db
from ..schemas.payment import PaymentCreate, PaymentResponse
from ..service.payment_service import get_payment, process_payment
#from ..models.payment import User
from ..service.payment_service import get_current_user
from ..core.auth import CurrentUser, get_current_user



router = APIRouter(prefix="/payments", tags=["Payments"])


@router.post("/process", response_model=PaymentResponse)
def process_payment_route(
    payment_data: PaymentCreate,
    db: Session = Depends(get_db),
    current_user: CurrentUser = Depends(get_current_user),
):
    
    return process_payment(db, payment_data, current_user)





@router.get("/{payment_id}", response_model=PaymentResponse)
def get_payment_route(
    payment_id: int,
    db: Session = Depends(get_db),
    current_user: CurrentUser = Depends(get_current_user),
):
    return get_payment(db, payment_id, current_user)