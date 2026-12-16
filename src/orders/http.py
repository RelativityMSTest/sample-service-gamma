"""Shared HTTP client: every outbound HTTP call of the service goes through build_client()."""

import httpx
from tenacity import AsyncRetrying, retry_if_exception, stop_after_attempt, wait_random_exponential

from orders import settings

TRANSIENT_STATUS = frozenset({408, 429, 500, 502, 503, 504})
IDEMPOTENT_METHODS = frozenset({"GET", "HEAD", "OPTIONS", "PUT", "DELETE"})


class TransientStatusError(Exception):
    def __init__(self, response: httpx.Response) -> None:
        super().__init__(f"transient status {response.status_code}")
        self.response = response


def is_transient(error: BaseException) -> bool:
    return isinstance(error, (TransientStatusError, httpx.TransportError))


class RetryingTransport(httpx.AsyncBaseTransport):
    """Retries idempotent requests on transient failures, with exponential backoff and jitter."""

    def __init__(self, inner: httpx.AsyncBaseTransport, attempts: int) -> None:
        self._inner = inner
        self._attempts = attempts

    async def handle_async_request(self, request: httpx.Request) -> httpx.Response:
        if request.method not in IDEMPOTENT_METHODS:
            return await self._inner.handle_async_request(request)
        retrying = AsyncRetrying(
            stop=stop_after_attempt(self._attempts),
            wait=wait_random_exponential(multiplier=1, max=8),
            retry=retry_if_exception(is_transient),
            reraise=True,
        )
        async for attempt in retrying:
            with attempt:
                response = await self._inner.handle_async_request(request)
                if response.status_code in TRANSIENT_STATUS:
                    await response.aclose()
                    raise TransientStatusError(response)
                return response
        raise AssertionError("unreachable")

    async def aclose(self) -> None:
        await self._inner.aclose()


def build_client(base_url: str, *, timeout: float = settings.HTTP_TIMEOUT_SECONDS) -> httpx.AsyncClient:
    transport = RetryingTransport(httpx.AsyncHTTPTransport(), attempts=settings.HTTP_MAX_ATTEMPTS)
    return httpx.AsyncClient(base_url=base_url, timeout=httpx.Timeout(timeout), transport=transport)
