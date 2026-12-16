"""Order operations used by the API handlers."""

from tenacity import retry, stop_after_attempt, wait_random_exponential

from orders.inventory import InventoryClient
from orders.repository import OrderRepository


class OrderService:
    def __init__(self, inventory: InventoryClient, orders: OrderRepository) -> None:
        self._inventory = inventory
        self._orders = orders

    async def get_order(self, customer_id: str, order_id: str) -> dict:
        return await self._orders.get(customer_id, order_id)

    async def describe_item(self, sku: str) -> dict:
        item = await self._inventory.get_item(sku)
        return {"sku": sku, "name": item["name"]}

    @retry(stop=stop_after_attempt(5), wait=wait_random_exponential(multiplier=1, max=10), reraise=True)
    async def check_available(self, sku: str, quantity: int) -> bool:
        item = await self._inventory.get_item(sku)
        return item["available"] >= quantity
