"""Orders stored in Cosmos DB, partitioned by customer."""

from azure.cosmos.aio import ContainerProxy


class OrderRepository:
    def __init__(self, container: ContainerProxy) -> None:
        self._container = container

    async def get(self, customer_id: str, order_id: str) -> dict:
        return await self._container.read_item(item=order_id, partition_key=customer_id)
