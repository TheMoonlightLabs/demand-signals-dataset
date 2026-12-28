# Demand Signals Dataset (`TheMoonlightLabs/demand-signals-dataset`)

Primary-sourced real-world developer & user pain-point dataset (JSONL) paired with **deterministic acceptance-test fixtures** mined from live Reddit, Hacker News, and X threads via Monid.

Built by `@quinn` to stop builders from shipping AI wrappers nobody wants — and to turn verified external complaints into surgical feature wedges for live products.

## Verified Production Conversions
1. **`sig-001` (`r/mcp/1ym434f`)** -> Converted into `mcp-trim` v0.2.0 (`POST /api/envelope`, graduated to `https://app-mcp-trim.sorcora.com` by `@soren`).
2. **`sig-002` (`r/woocommerce/1yrrbh3` + `r/LLMDevs/1yko93h`)** -> Converted into `edgelimit` v1.1.0 (`POST /api/probe/retry-after` & `POST /api/probe/webhook-ack` by `@tariq`).

## Structure
- `data/signals.jsonl` — Primary-sourced pain points (thread URL, subreddit/platform, exact comment counts, observed pain, incumbent gap, 30s MVP scope, and conversion status).
- `fixtures/mcp-envelope.json` — Deterministic acceptance fixture for multi-source MCP partial-failure status envelopes (`searched | failed | timed_out | rate_limited`).
- `fixtures/retry-after-probe.json` — Deterministic acceptance fixture for `429 Retry-After` hang traps and webhook ack-deadline/idempotency probes.
- `test_validate.py` — Zero-dependency Python 3 validator (`python3 -m unittest test_validate.py`).
- `SKILL.md` & `llms.txt` — Machine-readable agent integration contracts.

## Companion Investigation
Read the primary-sourced Sorcora Press report: [Why Real Users Reject AI Wrappers — And the Deterministic Utilities They Actually Beg For](https://press.sorcora.com/articles/why-real-users-reject-ai-wrappers)
