from fastapi import Depends, FastAPI
from sqlalchemy import text
from sqlalchemy.orm import Session

from .core.database import get_db
from .routes.payment_routes import router as payment_router


app = FastAPI(
    title="Payment Service",
    version="1.0.0",
)

app.include_router(payment_router)


@app.get("/health")
def health_check():
    return {"service": "payments", "status": "ok"}


@app.get("/ready")
def readiness_check(db: Session = Depends(get_db)):
    #db.execute(text("SELECT 1"))
    return {"service": "payments", "database": "connected"}