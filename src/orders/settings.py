"""Service settings, read once at start."""

import os

INVENTORY_URL = os.environ.get("INVENTORY_URL", "https://inventory.internal")
COSMOS_URL = os.environ.get("COSMOS_URL", "https://orders.documents.azure.com")
COSMOS_DATABASE = "orders"

# Every HTTP client built by orders.http uses these.
HTTP_TIMEOUT_SECONDS = 10.0
HTTP_MAX_ATTEMPTS = 3

NOTIFICATIONS_URL = os.environ.get("NOTIFICATIONS_URL", "https://notifications.internal")
