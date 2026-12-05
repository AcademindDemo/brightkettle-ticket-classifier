import anthropic

from helpdesk import format_orders, orders_for

MODEL = "claude-opus-5-5"
QUEUES = ["shipping", "refunds", "billing", "products", "account", "unsorted"]

client = anthropic.Anthropic()


def build_prompt(ticket):
    return (
        "Route the ticket to one queue: shipping, refunds, billing, products or account. "
        "If none fits, answer unsorted. Use refunds for clear refund requests "
        "and billing for anything payment-related.\n\n"
        f"Ticket: {ticket['text']}\n\n"
        f"Order history:\n{format_orders(orders_for(ticket['customer']))}"
    )


def classify(ticket):
    message = client.messages.create(
        model=MODEL,
        max_tokens=2000,
        output_config={"effort": "low"},
        messages=[{"role": "user", "content": build_prompt(ticket)}],
    )
    return next(block.text for block in message.content if block.type == "text")


def route(answer):
    queue = answer.strip()
    return queue if queue in QUEUES else None
