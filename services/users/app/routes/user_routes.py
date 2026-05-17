from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..core.database import get_db
from ..schemas.user import Token, UserCreate, UserLogin, UserResponse
from ..service.user_service import create_user, login_user, get_current_user

from ..core.security import create_access_token

from ..models.user import User

from fastapi.security import OAuth2PasswordRequestForm

from fastapi import Request
#from app.core.rate_limiter import limiter
router = APIRouter(prefix="/auth", tags=["Auth"])


@router.post("/register", response_model=UserResponse)
def register(user_data: UserCreate, db: Session = Depends(get_db)):
    return create_user(db, user_data)


@router.post("/login", response_model=Token)
#@limiter.limit("3/minute")
def login(request: Request, form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)):
    token = login_user(db, form_data.username, form_data.password)
    return token

@router.get("/me", response_model=UserResponse)
def get_me(current_user: User = Depends(get_current_user)):
    return current_user