from pydantic_settings import BaseSettings

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
ENV_FILE = BASE_DIR / ".env"

class Settings(BaseSettings):
    USERS_SERVICE_URL: str
    RESTAURANTS_SERVICE_URL: str
    ORDERS_SERVICE_URL: str
    PAYMENTS_SERVICE_URL: str

    class Config:
        env_file = ENV_FILE


settings = Settings()