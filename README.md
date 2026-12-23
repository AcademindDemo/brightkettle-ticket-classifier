# Brightkettle ticket classifier

Brightkettle (`brightkettletea.com`) is a made-up online tea shop. This project sorts its support tickets into one of five queues, `shipping`, `refunds`, `billing`, `products` and `account`, or `unsorted` when none fits, using Claude through the Anthropic Python SDK.

This is a demo for Academind's Claude Certified Developer course. It is written in Python, but the concepts are the same in any language Anthropic's SDKs serve.

All customers, orders and tickets in `data/` are made up.

## Run it

You need [uv](https://docs.astral.sh/uv/) and your own Anthropic API key.

```sh
export ANTHROPIC_API_KEY=your-key
uv run evaluate.py
```

`evaluate.py` classifies every ticket in `data/tickets.json` and counts how many Claude named correctly and how many the code routed to their expected queue. `chain.py` classifies the tickets you name, drafts a reply and checks it against Brightkettle's refund rule:

```sh
uv run chain.py T-48201 T-48203
```

Each run sends real requests and is billed to your key.

## The steps

Each commit is one step, tagged so you can check it out and run it:

1. `step-1-before`: one vague prompt with the ticket pasted into the instructions
2. `step-2-criteria`: criteria per queue in the system prompt, only recent orders, the ticket last
3. `step-3-tags`: each part of the prompt in its own XML tag
4. `step-4-examples`: four varied examples, including the refund-versus-billing borderline
5. `step-5-output`: the answer in `<category>` tags the code reads
6. `step-6-chain`: classify, draft and check as three requests
7. `step-7-data`: the ticket sanitized and passed as data in a tool result (also tagged `build-ticket-classifier`)
8. `claude-5-6`: the same classifier on Claude Opus 5.6
