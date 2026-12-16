"""Client of the pricing service."""

import asyncio

import httpx

PRICING_URL = "https://pricing.internal"


async def get_price(sku: str) -> float:
    async with httpx.AsyncClient(base_url=PRICING_URL, timeout=10.0) as client:
        for attempt in range(5):
            try:
                response = await client.get(f"/prices/{sku}")
                response.raise_for_status()
                return response.json()["amount"]
            except httpx.HTTPError:
                if attempt == 4:
                    raise
                await asyncio.sleep(1)
    raise AssertionError("unreachable")
