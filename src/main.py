from contextlib import asynccontextmanager

from fastapi import FastAPI
from httpx import AsyncClient

from api.exception_handlers import register_exception_handlers
from api.routers import payments as payments_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    client = AsyncClient()
    app.state.bank_http_client = client
    try:
        yield
    finally:
        await client.aclose()


app = FastAPI(lifespan=lifespan)

register_exception_handlers(app)
app.include_router(payments_router.router)
