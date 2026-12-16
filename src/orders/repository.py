"""Orders stored in Cosmos DB, partitioned by customer."""

from azure.cosmos.aio import ContainerProxy


class OrderRepository:
    def __init__(self, container: ContainerProxy) -> None:
        self._container = container

    async def get(self, customer_id: str, order_id: str) -> dict:
        return await self._container.read_item(item=order_id, partition_key=customer_id)

    async def list_for_customer(self, customer_id: str, limit: int = 50) -> list[dict]:
        query = "SELECT TOP @limit * FROM o WHERE o.customerId = @customerId ORDER BY o._ts DESC"
        parameters = [{"name": "@limit", "value": limit}, {"name": "@customerId", "value": customer_id}]
        items = self._container.query_items(query=query, parameters=parameters, partition_key=customer_id)
        return [item async for item in items]
