// Cloudflare Pages Function: functions/api/rfq.js  ->  served at /api/rfq
//
// A generic quote-request (RFQ) endpoint that people and AI agents can call.
//   GET  /api/rfq  -> describes the endpoint and its fields (handy for agents)
//   POST /api/rfq  -> validates a JSON request; with "dry_run": true it returns
//                     the validated request and a non-binding estimate without
//                     sending anything; otherwise it forwards the request to a
//                     form relay (Web3Forms by default, or any JSON webhook).
//
// Configuration comes from environment variables / secrets set in the
// Cloudflare dashboard (Settings > Variables and Secrets). Nothing secret is
// hardcoded here:
//   RFQ_ACCESS_KEY    Web3Forms access key (or bearer token for a webhook)
//   RFQ_WEBHOOK_URL   optional; defaults to https://api.web3forms.com/submit
//   RFQ_CATALOG       optional JSON price list, e.g.
//                     {"starter":{"name":"Starter","base_usd":1000},
//                      "pro":{"name":"Pro","base_usd":2500}}
//
// Deploy: put this file at functions/api/rfq.js in a Cloudflare Pages project.

const DEFAULT_RELAY = "https://api.web3forms.com/submit";

const CORS = {
  "Access-Control-Allow-Origin": "*",
  "Access-Control-Allow-Methods": "GET, POST, OPTIONS",
  "Access-Control-Allow-Headers": "Content-Type, Accept",
  "Content-Type": "application/json; charset=utf-8",
};

const json = (body, status = 200) =>
  new Response(JSON.stringify(body, null, 2), { status, headers: CORS });

const clean = (value, max) => (typeof value === "string" ? value.trim().slice(0, max) : "");

function loadCatalog(env) {
  if (!env || !env.RFQ_CATALOG) return {};
  try {
    const parsed = JSON.parse(env.RFQ_CATALOG);
    return parsed && typeof parsed === "object" ? parsed : {};
  } catch {
    return {};
  }
}

export function onRequestOptions() {
  return new Response(null, { status: 204, headers: CORS });
}

export function onRequestGet({ env }) {
  const catalog = loadCatalog(env);
  return json({
    endpoint: "/api/rfq",
    method: "POST",
    content_type: "application/json",
    supports_dry_run: true,
    required_fields: ["name", "email"],
    optional_fields: {
      organization: "string",
      product: Object.keys(catalog).length ? Object.keys(catalog) : "string (product or tier id)",
      quantity: "integer >= 1 (default 1)",
      notes: "string (max 2000 chars)",
      dry_run: "boolean: validate and estimate without sending",
    },
    catalog: Object.keys(catalog).length ? catalog : undefined,
  });
}

export async function onRequestPost({ request, env }) {
  let body;
  try {
    body = await request.json();
  } catch {
    return json({ ok: false, error: "Invalid JSON payload." }, 400);
  }
  if (!body || typeof body !== "object" || Array.isArray(body)) {
    return json({ ok: false, error: "Request body must be a JSON object." }, 400);
  }

  // Honeypot: real users and agents leave this empty; simple bots fill it.
  if (body.website) return json({ ok: false, error: "Invalid request." }, 400);

  const errors = [];
  const name = clean(body.name, 120);
  const email = clean(body.email, 160);
  const organization = clean(body.organization, 160);
  const product = clean(body.product, 80).toLowerCase();
  const notes = clean(body.notes, 2000);
  const quantity = body.quantity === undefined ? 1 : body.quantity;

  if (name.length < 2) errors.push("'name' is required (at least 2 characters).");
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) errors.push("'email' must be a valid email address.");
  if (!Number.isInteger(quantity) || quantity < 1 || quantity > 1000) {
    errors.push("'quantity' must be an integer between 1 and 1000.");
  }

  const catalog = loadCatalog(env);
  const item = product ? catalog[product] : undefined;
  if (product && Object.keys(catalog).length && !item) {
    errors.push(`'product' must be one of: ${Object.keys(catalog).join(", ")}.`);
  }
  if (errors.length) return json({ ok: false, errors }, 400);

  const unit = item && typeof item.base_usd === "number" ? item.base_usd : null;
  const estimate = unit === null ? null : unit * quantity;

  const summary = {
    name,
    email,
    organization: organization || "Not specified",
    product: item ? item.name || product : product || "Not specified",
    quantity,
    estimated_total_usd: estimate,
    estimate_note: estimate === null ? "Priced on request" : "Non-binding estimate",
    notes: notes || "None",
  };

  if (body.dry_run === true) {
    return json({ ok: true, dry_run: true, submitted: false, validated_request: summary });
  }

  const key = env && env.RFQ_ACCESS_KEY;
  if (!key) {
    return json({ ok: false, submitted: false, error: "Quote relay is not configured." }, 503);
  }
  const relay = (env && env.RFQ_WEBHOOK_URL) || DEFAULT_RELAY;

  try {
    const res = await fetch(relay, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        Accept: "application/json",
        ...(relay === DEFAULT_RELAY ? {} : { Authorization: `Bearer ${key}` }),
      },
      body: JSON.stringify({
        ...(relay === DEFAULT_RELAY ? { access_key: key } : {}),
        subject: "New quote request (RFQ)",
        replyto: email,
        ...summary,
      }),
    });
    const result = await res.json().catch(() => ({}));
    if (res.ok && result.success !== false) {
      return json({ ok: true, submitted: true, summary });
    }
    return json({ ok: false, submitted: false, error: "Upstream delivery failed." }, 502);
  } catch {
    return json({ ok: false, submitted: false, error: "Network error contacting quote relay." }, 502);
  }
}
