from sqlalchemy import select, desc, and_
from .models import Price
from .db import AsyncSessionLocal

async def create_price(ticker: str, price: float, timestamp: int):
    async with AsyncSessionLocal() as session:
        p = Price(ticker=ticker, price=price, timestamp=timestamp)
        session.add(p)
        await session.commit()
        await session.refresh(p)
        return p

async def get_all_by_ticker(ticker: str):
    async with AsyncSessionLocal() as session:
        q = select(Price).where(Price.ticker == ticker).order_by(Price.timestamp.asc())
        res = await session.execute(q)
        return res.scalars().all()

async def get_latest_by_ticker(ticker: str):
    async with AsyncSessionLocal() as session:
        q = select(Price).where(Price.ticker == ticker).order_by(desc(Price.timestamp)).limit(1)
        res = await session.execute(q)
        return res.scalars().first()

async def get_by_ticker_date_range(ticker: str, start_ts: int | None, end_ts: int | None):
    async with AsyncSessionLocal() as session:
        conds = [Price.ticker == ticker]
        if start_ts is not None:
            conds.append(Price.timestamp >= start_ts)
        if end_ts is not None:
            conds.append(Price.timestamp <= end_ts)
        q = select(Price).where(and_(*conds)).order_by(Price.timestamp.asc())
        res = await session.execute(q)
        return res.scalars().all()
