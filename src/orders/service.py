"""Order operations used by the API handlers."""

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

    async def recent_orders(self, customer_id: str) -> list[dict]:
        return await self._orders.list_for_customer(customer_id, limit=20)
