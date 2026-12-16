"""Client of the notifications service."""

import httpx

from orders import settings
from orders.http import build_client


class NotificationsClient:
    def __init__(self, client: httpx.AsyncClient | None = None) -> None:
        self._client = client or build_client(settings.NOTIFICATIONS_URL)

    async def get_preferences(self, customer_id: str) -> dict:
        response = await self._client.get(f"/customers/{customer_id}/preferences")
        response.raise_for_status()
        return response.json()
