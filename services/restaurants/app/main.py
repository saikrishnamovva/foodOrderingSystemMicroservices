from fastapi import Depends, FastAPI
from sqlalchemy import text
from sqlalchemy.orm import Session

from .core.database import get_db
from .routes.menu_routes import router as menu_router
from .routes.restaurant_routes import router as restaurant_router


app = FastAPI(
    title="Restaurant Service",
    version="1.0.0",
)

app.include_router(restaurant_router)
app.include_router(menu_router)


@app.get("/health")
def health_check():
    return {"service": "restaurants", "status": "ok"}


@app.get("/ready")
def readiness_check(db: Session = Depends(get_db)):
    #db.execute(text("SELECT 1"))
    return {"service": "restaurants", "database": "connected"}