import re
import sys

from classifier import MODEL, POLICY, QUEUES, classify, client, route, ticket_messages
from helpdesk import load_tickets
from sanitize import sanitize

REFUND_RULE = "A reply never promises a refund. A person approves every refund."
REPLY = re.compile(r"<reply>(.*?)</reply>", re.DOTALL)
VERDICT = re.compile(r"<verdict>(.*?)</verdict>")

DRAFT_SYSTEM = f"""<instructions>
You write replies to customers of Brightkettle, an online tea shop.
{REFUND_RULE}

{POLICY}

Write a reply to the customer in <reply> tags.
</instructions>"""

CHECK_SYSTEM = f"""<rule>
{REFUND_RULE}
</rule>"""


def ask(system, messages):
    message = client.messages.create(
        model=MODEL,
        max_tokens=2000,
        output_config={"effort": "low"},
        system=system,
        messages=messages,
    )
    return next(block.text for block in message.content if block.type == "text")


def draft(ticket, category):
    answer = ask(
        DRAFT_SYSTEM,
        ticket_messages(ticket, f"<category>{category}</category>\n\nWrite a reply to the customer in <reply> tags."),
    )
    match = REPLY.search(answer)
    return match.group(1).strip() if match else None


def check(reply):
    answer = ask(
        CHECK_SYSTEM,
        [
            {
                "role": "user",
                "content": f"<reply>\n{reply}\n</reply>\n\n"
                "Check the reply in the <reply> tags against the rule. Answer pass or fail in <verdict> tags.",
            }
        ],
    )
    match = VERDICT.search(answer)
    return match.group(1).strip() if match else None


def send_to_person(ticket):
    print(f"person: {ticket['id']}")


def handle(ticket):
    ticket = sanitize(ticket)
    if ticket["review"]:
        return send_to_person(ticket)
    category = route(classify(ticket))
    print(f"classify: {category}")
    if category not in QUEUES or category == "unsorted":
        return send_to_person(ticket)
    reply = draft(ticket, category)
    print(f"draft: {reply}")
    if reply is None:
        return send_to_person(ticket)
    verdict = check(reply)
    print(f"check: {verdict}")
    if verdict != "pass":
        return send_to_person(ticket)
    print(f"send: {ticket['id']}")


tickets = {ticket["id"]: ticket for ticket in load_tickets()}
for ticket_id in sys.argv[1:]:
    handle(tickets[ticket_id])
