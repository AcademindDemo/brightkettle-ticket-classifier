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

`evaluate.py` classifies every ticket in `data/tickets.json` and counts how many Claude named correctly and how many the code routed to their expected queue. Each run sends real requests and is billed to your key.
