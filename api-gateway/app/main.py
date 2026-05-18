from fastapi import FastAPI, Request

from .config import settings
from .gateway import proxy_request


app = FastAPI(
    title="API Gateway",
    version="1.0.0",
)


@app.get("/health")
def health_check():
    return {"service": "api-gateway", "status": "ok"}


@app.api_route(
    "/auth/{path:path}",
    methods=["GET", "POST", "PUT", "PATCH", "DELETE"],
)
async def auth_proxy(path: str, request: Request):
    return await proxy_request(
        request,
        f"{settings.USERS_SERVICE_URL}/auth/{path}",
    )


@app.api_route(
    "/users/{path:path}",
    methods=["GET", "POST", "PUT", "PATCH", "DELETE"],
)
async def users_proxy(path: str, request: Request):
    return await proxy_request(
        request,
        f"{settings.USERS_SERVICE_URL}/users/{path}",
    )


@app.api_route(
    "/restaurants/{path:path}",
    methods=["GET", "POST", "PUT", "PATCH", "DELETE"],
)
async def restaurants_proxy(path: str, request: Request):
    return await proxy_request(
        request,
        f"{settings.RESTAURANTS_SERVICE_URL}/restaurants/{path}",
    )


@app.api_route(
    "/menu-items/{path:path}",
    methods=["GET", "POST", "PUT", "PATCH", "DELETE"],
)
async def menu_items_proxy(path: str, request: Request):
    return await proxy_request(
        request,
        f"{settings.RESTAURANTS_SERVICE_URL}/menu-items/{path}",
    )


@app.api_route(
    "/orders/{path:path}",
    methods=["GET", "POST", "PUT", "PATCH", "DELETE"],
)
async def orders_proxy(path: str, request: Request):
    return await proxy_request(
        request,
        f"{settings.ORDERS_SERVICE_URL}/orders/{path}",
    )


@app.api_route(
    "/payments/{path:path}",
    methods=["GET", "POST", "PUT", "PATCH", "DELETE"],
)
async def payments_proxy(path: str, request: Request):
    return await proxy_request(
        request,
        f"{settings.PAYMENTS_SERVICE_URL}/payments/{path}",
    )