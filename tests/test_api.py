import pytest
from httpx import AsyncClient
from app.main import app
from app import crud

@pytest.mark.asyncio
async def test_get_latest_not_found(monkeypatch):
    async def fake_get_latest_by_ticker(ticker):
        return None
    monkeypatch.setattr(crud, "get_latest_by_ticker", fake_get_latest_by_ticker)

    async with AsyncClient(app=app, base_url="http://test") as ac:
        r = await ac.get("/prices/latest", params={"ticker": "btc_usd"})
    assert r.status_code == 404

@pytest.mark.asyncio
async def test_get_all_returns_list(monkeypatch):
    async def fake_get_all_by_ticker(ticker):
        class Fake:
            id = 1
            ticker = ticker
            price = 123.45
            timestamp = 1600000000
        return [Fake()]
    monkeypatch.setattr(crud, "get_all_by_ticker", fake_get_all_by_ticker)

    async with AsyncClient(app=app, base_url="http://test") as ac:
        r = await ac.get("/prices/all", params={"ticker": "btc_usd"})
    assert r.status_code == 200
    data = r.json()
    assert isinstance(data, list)
    assert data[0]['ticker'] == 'btc_usd'
