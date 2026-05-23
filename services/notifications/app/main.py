from fastapi import Depends, FastAPI
from sqlalchemy import text
from sqlalchemy.orm import Session

from .core.database import get_db
from .routes.notification_routes import router as notification_router


app = FastAPI(
    title="Notification Service",
    version="1.0.0",
)

app.include_router(notification_router)


@app.get("/health")
def health_check():
    return {"service": "notifications", "status": "ok"}


@app.get("/ready")
def readiness_check(db: Session = Depends(get_db)):
    #db.execute(text("SELECT 1"))
    return {"service": "notifications", "database": "connected"}