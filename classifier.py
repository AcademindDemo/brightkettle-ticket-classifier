import anthropic

from helpdesk import format_orders, recent_orders

MODEL = "claude-opus-5-5"
QUEUES = ["shipping", "refunds", "billing", "products", "account", "unsorted"]

SYSTEM = """<instructions>
You sort support tickets for Brightkettle, an online tea shop, into exactly one queue.

shipping: where an order is, or a late or lost parcel
refunds: the customer wants money back for a charge or order
billing: payment details, invoices or plan prices, and no return is requested
products: a question about a tea, brewing or stock
account: signing in, a password or the account's email

If no queue fits, answer unsorted. A person reviews every unsorted ticket; a ticket in the wrong queue goes to the wrong team.
</instructions>

<examples>
<example>
<ticket>I was charged twice for my Earl Grey subscription.</ticket>
<reason>The customer is owed a refund for the second charge.</reason>
<queue>refunds</queue>
</example>
<example>
<ticket>Why was my card charged on the 3rd, not the 1st?</ticket>
<reason>Both mention a card charge, but only one is about getting money back.</reason>
<queue>billing</queue>
</example>
<example>
<ticket>The tin arrived crushed. Can I get my money back?</ticket>
<reason>This is a refund request without mentioning a charge.</reason>
<queue>refunds</queue>
</example>
<example>
<ticket>Can I get an invoice with our company name?</ticket>
<reason>This is a billing document request with no return involved.</reason>
<queue>billing</queue>
</example>
</examples>"""

client = anthropic.Anthropic()


def build_prompt(ticket):
    return (
        f"<order_history>\n{format_orders(recent_orders(ticket['customer']))}\n</order_history>\n\n"
        f"<ticket>\n{ticket['text']}\n</ticket>\n\n"
        "Which queue does the ticket in the <ticket> tags belong to?"
    )


def classify(ticket):
    message = client.messages.create(
        model=MODEL,
        max_tokens=2000,
        output_config={"effort": "low"},
        system=SYSTEM,
        messages=[{"role": "user", "content": build_prompt(ticket)}],
    )
    return next(block.text for block in message.content if block.type == "text")


def route(answer):
    queue = answer.strip()
    return queue if queue in QUEUES else None
