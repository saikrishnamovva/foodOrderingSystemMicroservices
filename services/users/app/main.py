from fastapi import Depends, FastAPI
#from sqlalchemy import text
from sqlalchemy import engine
from sqlalchemy.orm import Session

from .core.database import Base, get_db
from .routes.user_routes import router as user_router


app = FastAPI(
    title="User Service",
    version="1.0.0",
)
#Base.metadata.create_all(bind=engine)
app.include_router(user_router)


@app.get("/health")
def health_check():
    return {"service": "users", "status": "ok"}


@app.get("/ready")
def readiness_check(db: Session = Depends(get_db)):
    #db.execute(text("SELECT 1"))
    return {"service": "users", "database": "connected"}