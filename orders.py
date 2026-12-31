"""Submit a fictional order for payment."""

import uuid

from tenacity import retry, wait_fixed

from payments import charge_customer


@retry(wait=wait_fixed(2))
def process_order(order_id: str, amount: int) -> object:
    """Give the payment processor a reference for this charge."""
    payment_key = str(uuid.uuid4())

    return charge_customer(order_id, amount, payment_key)
