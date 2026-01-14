from fastapi import APIRouter, HTTPException, Query
from typing import List
from . import crud, schemas

router = APIRouter(prefix="/prices", tags=["prices"])

@router.get("/all", response_model=List[schemas.PriceOut])
async def get_all(ticker: str = Query(..., description="ticker, e.g. btc_usd or eth_usd")):
    data = await crud.get_all_by_ticker(ticker)
    return data

@router.get("/latest", response_model=schemas.PriceOut)
async def get_latest(ticker: str = Query(..., description="ticker, e.g. btc_usd")):
    data = await crud.get_latest_by_ticker(ticker)
    if not data:
        raise HTTPException(status_code=404, detail="Not found")
    return data

@router.get("/by_date", response_model=List[schemas.PriceOut])
async def get_by_date(
    ticker: str = Query(..., description="ticker"),
    start: int | None = Query(None, description="start unix timestamp (seconds)"),
    end: int | None = Query(None, description="end unix timestamp (seconds)")
):
    data = await crud.get_by_ticker_date_range(ticker, start, end)
    return data
