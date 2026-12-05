import json
from pathlib import Path

DATA = Path(__file__).parent / "data"


def load_tickets():
    return json.loads((DATA / "tickets.json").read_text())


def orders_for(customer):
    return json.loads((DATA / "orders.json").read_text())[customer]


def format_orders(orders):
    return "\n".join(f"{o['date']}  {o['order']}  {o['item']}  {o['amount']}" for o in orders)


def recent_orders(customer, count=5):
    return orders_for(customer)[-count:]
