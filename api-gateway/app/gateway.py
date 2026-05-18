import httpx
from fastapi import HTTPException, Request, Response


async def proxy_request(request: Request, target_url: str):
    async with httpx.AsyncClient() as client:
        try:
            body = await request.body()

            response = await client.request(
                method=request.method,
                url=target_url,
                headers={
                    key: value
                    for key, value in request.headers.items()
                    if key.lower() != "host"
                },
                content=body,
                params=request.query_params,
            )

            return Response(
                content=response.content,
                status_code=response.status_code,
                headers=dict(response.headers),
                media_type=response.headers.get("content-type"),
            )

        except httpx.RequestError:
            raise HTTPException(
                status_code=503,
                detail="Upstream service unavailable",
            )