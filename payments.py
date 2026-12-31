"""Payment adapter for static analysis only."""

import requests
from tenacity import retry, stop_after_attempt


@retry(stop=stop_after_attempt(4), reraise=True)
def charge_customer(order_id: str, amount: int, key: str) -> object:
    """Reuse the supplied key for every payment attempt."""
    response = requests.post(
        "https://payments.example/charge",
        headers={"Idempotency-Key": key},
        json={"order_id": order_id, "amount": amount},
        timeout=5,
    )
    response.raise_for_status()
    return response.json()
