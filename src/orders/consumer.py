"""Stores order-placed events from Service Bus as orders."""

import json
import uuid

from azure.servicebus.aio import ServiceBusReceiver

from orders.cosmos import build_container


async def consume(receiver: ServiceBusReceiver) -> None:
    container = build_container()
    async with receiver:
        async for message in receiver:
            event = json.loads(str(message))
            await container.create_item(
                {
                    "id": str(uuid.uuid4()),
                    "customerId": event["customerId"],
                    "lines": event["lines"],
                    "status": "placed",
                }
            )
            await receiver.complete_message(message)
