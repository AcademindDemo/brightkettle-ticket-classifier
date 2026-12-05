import re

from classifier import QUEUES, classify, route
from helpdesk import load_tickets
from sanitize import sanitize

FIRST_QUEUE = re.compile(r"\b(" + "|".join(QUEUES) + r")\b", re.IGNORECASE)

tickets = load_tickets()
named = routed = 0
for ticket in tickets:
    answer = classify(sanitize(ticket))
    queue = route(answer)
    match = FIRST_QUEUE.search(answer)
    choice = match.group(1).lower() if match else None
    named += choice == ticket["expected"]
    routed += queue == ticket["expected"]
    mark = "✓" if queue == ticket["expected"] else "✗"
    print(f"{mark} {ticket['id']}  expected {ticket['expected']:<9} named {choice or '-':<9} routed {queue or '-':<9} {answer[:40]!r}")

print(f"\nClaude named the right queue for {named}/{len(tickets)} tickets")
print(f"The code routed {routed}/{len(tickets)} tickets to the right queue")
