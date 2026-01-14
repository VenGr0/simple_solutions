from fastapi import FastAPI
from contextlib import asynccontextmanager
from .api import router as api_router
from .db import init_db

@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()
    yield

app = FastAPI(title="Deribit Index Prices", lifespan=lifespan)

app.include_router(api_router)
