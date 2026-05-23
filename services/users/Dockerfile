FROM python:3.13-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY services/users/app ./app
COPY shared ./shared

COPY services/users/alembic.ini .
COPY services/users/alembic ./alembic

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0"]