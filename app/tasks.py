import asyncio
import time
import json
from aiohttp import ClientSession
from .config import settings
from .crud import create_price

DERIBIT_RPC_PATH = "/api/v2/public/get_index_price"

async def fetch_index_price(session: ClientSession, index_name: str):
    url = settings.DERIBIT_BASE_URL.rstrip("/") + DERIBIT_RPC_PATH
    payload = {
        "jsonrpc": "2.0",
        "id": int(time.time()),
        "method": "public/get_index_price",
        "params": {"index_name": index_name}
    }
    async with session.post(url, json=payload, timeout=10) as resp:
        resp.raise_for_status()
        data = await resp.json()
        if "result" in data and data["result"]:
            if "index_price" in data["result"]:
                return float(data["result"]["index_price"])
        raise ValueError("Unexpected response format: " + json.dumps(data))

async def fetch_and_store_async():
    async with ClientSession() as session:
        results = {}
        for idx in ("btc_usd", "eth_usd"):
            try:
                price = await fetch_index_price(session, idx)
                results[idx] = price
            except Exception as e:
                print("Error fetching", idx, e)
        now_ts = int(time.time())
        for ticker, price in results.items():
            await create_price(ticker=ticker, price=price, timestamp=now_ts)

from .celery_app import celery

@celery.task(name="app.tasks.fetch_and_store_prices")
def fetch_and_store_prices():
    asyncio.run(fetch_and_store_async())
