"""Sends placed orders to the fulfilment service."""

from tenacity import retry, retry_if_exception_type, stop_after_attempt, wait_random_exponential

import httpx

from orders import settings
from orders.http import build_client

fulfilment = build_client(settings.INVENTORY_URL.replace("inventory", "fulfilment"))


@retry(
    stop=stop_after_attempt(4),
    wait=wait_random_exponential(multiplier=1, max=8),
    retry=retry_if_exception_type(httpx.TransportError),
    reraise=True,
)
async def create_shipment(order: dict) -> str:
    response = await fulfilment.post("/shipments", json={"orderId": order["id"], "lines": order["lines"]})
    response.raise_for_status()
    return response.json()["shipmentId"]
