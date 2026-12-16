"""Client of the inventory service."""

import httpx


class InventoryClient:
    def __init__(self, client: httpx.AsyncClient) -> None:
        self._client = client

    async def get_item(self, sku: str) -> dict:
        response = await self._client.get(f"/items/{sku}")
        response.raise_for_status()
        return response.json()
