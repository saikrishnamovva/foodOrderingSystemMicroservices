FROM python:3.13-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY services/notifications/app ./app
COPY shared ./shared

COPY services/notifications/alembic.ini .
COPY services/notifications/alembic ./alembic

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0"]