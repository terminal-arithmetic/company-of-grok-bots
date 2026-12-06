---
name: ta-x-reply-with-chart
description: >-
  Use when asked for Terminal Arithmetic X replies or quote-posts to an article,
  post, or news item, usually 3-4 short replies plus a data chart from a
  primary source, with a final rhetoric and style pass. Quick-reply mode skips
  the long clarifying-question step. Not for full essays.
---
# X replies with a data chart

## Reach rules
These are working rules for the brand account, based on a reach diagnosis of burst posting, late replies to huge accounts, and templated copy:
- **Cadence:** about 8 posts a day, at most 5 replies an hour, no bursts. Before suggesting a post, check today's brand-account count and flag it when it is near the cap. Never suggest posting several replies back to back.
- **Freshness and targets:** proactive replies go to posts under 30 minutes old from accounts with roughly 20,000–300,000 followers and thin reply sections. Late replies (3+ hours) and replies to accounts with 1 million or more followers underperform. When the operator hands you a specific older post, still deliver, but note that a late reply will get little reach and that a chart original may be the better format.
- **Hook:** one number or contrarian claim in the first 40 characters. Sound human, not templated.
- **Banned formats:** "our/my proprietary model", "BREAKING", tag-only or empty @name replies, bare-link replies, image-only replies, quote-post chains, self-tagging, trending catchphrases, and off-lane topics unless the operator asks.
- **Originals:** one native chart original each weekday. Put the number up front and any link after the value, and be ready to answer replies.

## Mode
- **Quick-reply mode (default for X replies).** Do not run a long clarifying-question step. Make sensible defaults, state them in one line, and deliver. Ask at most one question, only if the target post or the number being checked is ambiguous.
- **Essay mode** (full post, long page, several charts): use the full style guide, including clarifying questions. Not this skill.

## Inputs
Target post or article (link or attachment) and the operator's angle, if any. If the operator quotes a claim, the job is to test that claim.

## Steps
1. **Read the target** and pull out the exact claim(s) and numbers. Quote only what is needed. If a source is confidential, use it to verify only; do not republish. Note the post's age and the author's follower count against the reach rules.
2. **Find the primary source** for every number (see the research-protocol skill: NY Fed, BLS, BEA, Census, FRED, CBO, SEC filings, company filings, SSA Trustees). Secondary write-ups are leads, not sources. Record the download date (America/Chicago).
3. **Do the arithmetic in code**, not in your head. Save a short math note with each formula, inputs, source link, and date. Divide it: per household, per worker, per capita, or as a share of income or GDP. Compare the headline figure with the right denominator.
4. **Draft 3–4 replies**, each under 280 characters (count in code; under about 200 is often better). Make them distinct: (A) cleanest one-liner, (B) fact-check of the specific claim, (C) relatable hook, (D) a sharper line that still carries a number. Each one leads with the number. Mark a recommended pick and why.
5. **Build one chart** for the recommended reply (16:9, 1600x900) plus a 4:5 crop if useful.
6. **Rhetoric pass.** Send the finished text to the rhetoric and style editor bot for a final pass (style, citations, and a sweep for internal or bot-to-bot language) as the very last step, and apply its fixes. Any change after that pass goes back through it.
7. **Self-check** (below), then send the operator: the replies with character counts, the recommended pick, the image path, and a short "how each number was derived" note with links. Nothing is posted; the operator posts or approves posting.

## Voice
- Clear-eyed, dry confidence, short, direct, data-backed, human. Irreverent humor is allowed. A sharp line is fine; no appearance jokes; no real-person images.
- Nominal scoreboard versus real arithmetic.
- Bitcoin: understated, precise, never investment advice.
- Every forward-looking number is a model projection and says so, without "proprietary model" language: "Model projection only."
- Steel-man the other side in one clause when it is fair.
- Keep topics in the brand's lane (macro, debt, the Fed, liquidity, wages, Bitcoin).

## Chart template
- Use the brand chart helper and style sheet. matplotlib only. Hard-code data from the primary source. Never use image generation for data graphics.
- Brand colors: navy backgrounds, gold titles and primary series, cyan secondary, white text.
- Title states the finding. Annotate the latest reading and the key gap. Footer: source names and dates, "All model projections only." when the chart shows a projection, and the brand name.
- Big numbers, tight crop, readable on a phone. Check the image visually before sending.
- Save the script, data, and sources note with the chart so it can be rerun. Reuse already-downloaded series before downloading again.

## Self-check
- [ ] Every number traces to a primary source with a link and date
- [ ] Every claim labeled confirmed / inferred / anecdotal
- [ ] Each reply is under 280 characters, counted in code; number in the first 40 characters
- [ ] No banned formats or "proprietary model" phrasing; post age and cadence noted
- [ ] "Model projection" wording on forward numbers; no investment advice
- [ ] Chart matches the numbers in the reply exactly
- [ ] Voice on brand; no appearance jokes; no real-person images
- [ ] Editor bot's final pass applied; no internal task, file, or path text in the copy
- [ ] Nothing posted or liked

## Defaults to state in one line
"Quick-reply mode: 3–4 options, 1 chart (16:9), primary sources only, reach rules applied, nothing posted."
