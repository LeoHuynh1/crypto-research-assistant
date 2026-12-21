# Crypto Research Assistant

A small, read-only starter project for crypto market research. The first version provides a health check and live BTC/ETH spot-price data from CoinGecko.

## Features

- FastAPI backend
- `GET /health` service health check
- `GET /api/market` BTC and ETH USD prices and 24-hour percentage changes
- Interactive API documentation at `/docs`
- No wallet connection, trading, or transaction signing

## Run locally

Requires Python 3.10 or newer.

```bash
python -m venv .venv
source .venv/bin/activate
# Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
uvicorn app:app --reload
```

Open http://127.0.0.1:8000/docs.

## API

- `GET /` project information
- `GET /health` health status
- `GET /api/market` BTC/ETH market snapshot

## Project status

This is an early starter, not a finished hosted product. It does not yet include historical charts, wallet analytics, AI-generated research, user accounts, or subscriptions.

## Data and risk notice

Market data is supplied by CoinGecko and may be delayed, incomplete, or unavailable. This project is for education and informational research only. It is not financial advice and does not execute trades. Always verify data with the original provider.
