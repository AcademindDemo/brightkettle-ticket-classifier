import re
import sys

MAX_LENGTH = 4000
HIDDEN = re.compile(r"<(\w+)[^>]*display:\s*none[^>]*>.*?</\1>", re.IGNORECASE | re.DOTALL)
HTML = re.compile(r"</?(?:div|span|p|br|b|i|u|a|font|style)\b[^>]*>", re.IGNORECASE)
INVISIBLE = re.compile("[​-‏⁠﻿\U000e0000-\U000e007f]")
OWN_TAGS = re.compile(
    r"<(?=/?(?:instructions|examples|example|ticket|reason|category|order_history|reply|verdict|rule)\b)",
    re.IGNORECASE,
)


def sanitize(ticket):
    text = ticket["text"]
    length = len(text)
    text = text[:MAX_LENGTH]
    text, hidden = HIDDEN.subn("", text)
    text, markup = HTML.subn("", text)
    review = bool(INVISIBLE.search(text))
    text, escaped = OWN_TAGS.subn("&lt;", text)
    ticket_id = ticket["id"].encode("unicode_escape").decode()
    print(
        f"sanitize: ticket={ticket_id} length={length} cut={max(length - MAX_LENGTH, 0)} "
        f"removed={hidden + markup} escaped={escaped} review={'yes' if review else 'no'}",
        file=sys.stderr,
    )
    return {**ticket, "text": text, "review": review}
