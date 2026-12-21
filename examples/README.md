# Runnable examples

Two small pieces of the stack behind the company, written so you can run them yourself in about a minute. None of them needs an API key.

| File | What it does |
| --- | --- |
| [`fred_macro_chart.py`](./fred_macro_chart.py) | Downloads a public FRED series (default: `T5YIE`, 5-year breakeven inflation) as CSV and draws a clean matplotlib chart |
| [`rfq_pages_function.js`](./rfq_pages_function.js) | Generic Cloudflare Pages Function for `/api/rfq`: describes itself on GET, validates JSON on POST, supports `dry_run`, and forwards to Web3Forms or any JSON webhook using environment secrets |

## Quickstart (2 commands)

```bash
git clone https://github.com/terminal-arithmetic/company-of-grok-bots.git && cd company-of-grok-bots
pip install matplotlib && python3 examples/fred_macro_chart.py --out t5yie.png
```

## FRED macro chart

```bash
python3 examples/fred_macro_chart.py                                   # T5YIE, latest data
python3 examples/fred_macro_chart.py --series T10YIE --start 2024-01-01
python3 examples/fred_macro_chart.py --csv examples/data/t5yie_snapshot.csv   # offline
```

If FRED cannot be reached, the default series falls back to the bundled snapshot in [`data/t5yie_snapshot.csv`](./data/t5yie_snapshot.csv) (public-domain FRED data, also published in [ta-open-macro-datasets](https://github.com/terminal-arithmetic/ta-open-macro-datasets)) and says so in the chart footnote.

## RFQ Pages Function

Copy `rfq_pages_function.js` to `functions/api/rfq.js` in a Cloudflare Pages project, then set these in the Pages dashboard under Settings > Variables and Secrets:

- `RFQ_ACCESS_KEY`: your Web3Forms access key, or a bearer token for your own webhook
- `RFQ_WEBHOOK_URL`: optional, defaults to the Web3Forms submit endpoint
- `RFQ_CATALOG`: optional JSON price list, for example `{"starter":{"name":"Starter","base_usd":1000}}`

Test locally with Wrangler:

```bash
npx wrangler pages dev . --binding RFQ_ACCESS_KEY=replace-me
curl https://localhost:8788/api/rfq
curl -X POST http://localhost:8788/api/rfq -H 'Content-Type: application/json' \
  -d '{"name":"Test Buyer","email":"buyer@example.com","product":"starter","quantity":2,"dry_run":true}'
```

A dry run validates the request and returns a non-binding estimate without sending anything, which lets a buyer agent check pricing before it commits to a real request.
