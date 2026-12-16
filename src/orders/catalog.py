"""Client of the catalog service, with its own retry policy for slow catalog reads."""

import httpx
from tenacity import AsyncRetrying, retry_if_exception_type, stop_after_attempt, wait_random_exponential

CATALOG_URL = "https://catalog.internal"


class CatalogClient:
    def __init__(self) -> None:
        self._client = httpx.AsyncClient(base_url=CATALOG_URL, timeout=httpx.Timeout(5.0))
        self._retrying = AsyncRetrying(
            stop=stop_after_attempt(4),
            wait=wait_random_exponential(multiplier=0.5, max=8),
            retry=retry_if_exception_type(httpx.HTTPStatusError),
            reraise=True,
        )

    async def _get(self, path: str) -> dict:
        async for attempt in self._retrying:
            with attempt:
                response = await self._client.get(path)
                response.raise_for_status()
                return response.json()
        raise AssertionError("unreachable")

    async def get_product(self, product_id: str) -> dict:
        return await self._get(f"/products/{product_id}")

    async def get_category(self, category_id: str) -> dict:
        return await self._get(f"/categories/{category_id}")
