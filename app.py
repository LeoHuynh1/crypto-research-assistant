from datetime import datetime, timezone
from typing import Any

import httpx
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="Crypto Research Assistant",
    description="A read-only crypto market research starter. Not investment advice.",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["GET"],
    allow_headers=["*"],
)

COINGECKO_URL = "https://api.coingecko.com/api/v3"


@app.get("/")
async def root() -> dict[str, str]:
    return {
        "name": "Crypto Research Assistant",
        "status": "running",
        "docs": "/docs",
        "disclaimer": "Informational research only; not investment advice.",
    }


@app.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok", "timestamp": datetime.now(timezone.utc).isoformat()}


@app.get("/api/market")
async def market() -> dict[str, Any]:
    params = {
        "vs_currency": "usd",
        "ids": "bitcoin,ethereum",
        "price_change_percentage": "24h",
    }
    try:
        async with httpx.AsyncClient(timeout=15.0) as client:
            response = await client.get(
                f"{COINGECKO_URL}/simple/price", params=params
            )
            response.raise_for_status()
            data = response.json()
    except (httpx.HTTPError, ValueError) as exc:
        raise HTTPException(
            status_code=502,
            detail="Market data provider is temporarily unavailable.",
        ) from exc

    return {
        "source": "CoinGecko",
        "fetched_at": datetime.now(timezone.utc).isoformat(),
        "currency": "USD",
        "assets": {
            symbol: {
                "price": data.get(asset_id, {}).get("usd"),
                "change_24h_pct": data.get(asset_id, {}).get(
                    "usd_24h_change"
                ),
            }
            for symbol, asset_id in (
                ("BTC", "bitcoin"),
                ("ETH", "ethereum"),
            )
        },
        "note": "Market data may be delayed. Verify independently.",
    }
