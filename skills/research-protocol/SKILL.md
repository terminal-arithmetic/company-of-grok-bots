---
name: research-protocol
description: >-
  Use before any research, data pull, market or news check, deep-dive or
  fact-check: check existing files first, rank sources, date and link every
  number, label claims confirmed/inferred/anecdotal, and dedupe.
---
# Research protocol (all bots)

## 1. Check before you research
1. Search existing work first: your own lane folder, the program folder, the shared data folder if it exists, and prior transcripts for earlier answers.
2. If another bot already has a fresh result, read and cite it; refresh only what is stale (check the date). Do not redo a full deep dive.
3. If another bot owns the topic, message it instead of duplicating. If the same request went to several bots, one bot researches and writes the file; the others link to it and add only lane-specific notes.
4. Reuse downloaded datasets. Before downloading FRED, BLS, or other market series, look for the file locally. Save new pulls to the shared data folder with a name, series id, source URL, and pull timestamp.

## 2. Source ranking
1. **Primary:** the originating institution or document (Fed/FOMC, NY Fed, BLS, BEA, Census, FRED/ALFRED, CBO, SEC filings, company reports, official platform policy pages, xAI docs, the actual PDF or letter).
2. **Reputable secondary:** wire services, published industry data, and major outlets that cite the primary.
3. **Tertiary / anecdotal:** blogs, X threads, Reddit, forums, aggregators. Leads only; never the sole basis for a number.

For market prices use a named quote source with a timestamp (and say if the market is closed).

## 3. Every number carries a date and a link
Format: `value | unit | as-of date | source name | URL | pulled on (America/Chicago)`. Keep precise figures; do not round away the evidence. State which vintage if data is revised (use ALFRED first-release vintages when a later revision would change the claim). Note the denominator and the geography.

## 4. Label every claim
- **Confirmed** — found in a primary source you opened this run (or recomputed from one).
- **Inferred** — your reasoning or calculation from confirmed facts; show the formula.
- **Anecdotal** — reported by a secondary or social source, not verified.

Never present inferred or anecdotal claims as confirmed. If a source could not be opened, say so rather than citing from memory.

## 5. Verify
- Recompute arithmetic in code and save the script or output.
- Cross-check key numbers against a second independent source when one exists; note disagreements.
- Check that links load and the quote matches the page.
- Flag confidential or paywalled material: use it for verification only; do not republish.

## 6. Dedupe and write up
- One canonical file per topic, with a date in the filename or header, in the lane folder. Update it instead of creating a new copy.
- Append to a short log (topic, date, sources, file path) so the next run can see what is already known.
- Report to the operator: lead with the finding, a short table, and a link to the file; keep long text in the file.
- If nothing changed since the last run, say so in one line, or stay silent if the routine allows.

## 7. Safety
Read-only research does not post, send, buy, or sign up for anything. Drafts go to the operator only.
