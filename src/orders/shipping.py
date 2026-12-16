"""Shipping quotes from the carrier API."""

import requests

CARRIER_URL = "https://api.carrier.example/v2"


def get_quote(postcode: str, weight_kg: float) -> float:
    response = requests.get(f"{CARRIER_URL}/quotes", params={"postcode": postcode, "weight": weight_kg})
    response.raise_for_status()
    return response.json()["price"]
