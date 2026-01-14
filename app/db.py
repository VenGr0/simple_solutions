from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker
from .config import settings
import asyncio

engine = create_async_engine(settings.DATABASE_URL, future=True, echo=False)
AsyncSessionLocal = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)

async def init_db():
    from .models import Base
    max_retries = 10
    retry_count = 0
    while retry_count < max_retries:
        try:
            async with engine.begin() as conn:
                await conn.run_sync(Base.metadata.create_all)
            return
        except Exception as e:
            retry_count += 1
            if retry_count >= max_retries:
                raise
            print(f"DB connection failed, retrying... ({retry_count}/{max_retries})")
            await asyncio.sleep(1)
