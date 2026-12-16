"""The orders container. The SDK retries throttled and transient requests with these settings."""

from azure.cosmos.aio import ContainerProxy, CosmosClient
from azure.identity.aio import DefaultAzureCredential

from orders import settings


def build_container() -> ContainerProxy:
    client = CosmosClient(
        settings.COSMOS_URL,
        credential=DefaultAzureCredential(),
        retry_total=5,
        retry_backoff_factor=0.8,
        retry_backoff_max=30,
        connection_timeout=10,
        read_timeout=30,
    )
    return client.get_database_client(settings.COSMOS_DATABASE).get_container_client("orders")
