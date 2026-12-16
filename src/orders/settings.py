"""Service settings, read once at start."""

import os

INVENTORY_URL = os.environ.get("INVENTORY_URL", "https://inventory.internal")
COSMOS_URL = os.environ.get("COSMOS_URL", "https://orders.documents.azure.com")
COSMOS_DATABASE = "orders"

# Every HTTP client built by orders.http uses these.
HTTP_TIMEOUT_SECONDS = 10.0
HTTP_MAX_ATTEMPTS = 3

PAYMENTS_URL = os.environ.get("PAYMENTS_URL", "https://payments.internal")
PAYMENTS_TIMEOUT_SECONDS = 20.0
# Checkout answers the API gateway, which gives up after this.
CHECKOUT_DEADLINE_SECONDS = 15.0
