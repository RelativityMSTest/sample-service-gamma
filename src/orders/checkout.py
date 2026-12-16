"""Checkout: authorises the payment of an order within the checkout deadline."""

import asyncio

from orders import settings
from orders.http import build_client

payments = build_client(settings.PAYMENTS_URL, timeout=settings.PAYMENTS_TIMEOUT_SECONDS)


async def authorise(order_id: str) -> dict:
    async with asyncio.timeout(settings.CHECKOUT_DEADLINE_SECONDS):
        response = await payments.get(f"/authorisations/{order_id}")
        response.raise_for_status()
        return response.json()
