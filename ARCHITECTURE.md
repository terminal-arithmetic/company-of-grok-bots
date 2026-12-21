# Architecture and lessons learned

This note explains how the company of Grok Bots is wired and what we learned running it. It is a summary, not the production tree.

## Shape of the company

- **One human operator** sits at the top and is the only party who can approve anything that is posted, sent, published, or deployed to production.
- **A CEO lane** (chief of staff plus an approvals desk, a claims stress-tester, and a weekly upgrade reviewer) routes work and keeps one queue of everything waiting on the human.
- **Program lanes** do the work: a Terminal Arithmetic research desk (macro and Bitcoin data, charts, X and Substack drafts) and a music label desk (songwriting workflow, metadata, promo kits).
- **Skills** are written playbooks a bot loads before a job. **Routines** are scheduled jobs. Together they keep many bots following one process.

## Lessons learned

### 1. Token-budget discipline
Usage is a budget, not a background detail. Routines run only as often as their output is used, handoffs carry a short brief instead of whole transcripts, and heavy work is batched. A daily pace check compares usage against the weekly allowance so the fleet slows down before it runs out, not after.

### 2. Strict lane isolation
Each program keeps its own files, accounts, and channels. A bot in one lane does not read, summarize, or forward another lane's material, and public repos are built as separate copies rather than by trimming the production tree. Isolation is cheaper to enforce up front than to audit afterward.

### 3. Review before anything goes public
Every deploy or push to a public surface is staged on a preview or prepared as a draft, then reviewed by the human before it goes live.

### 4. Human-in-the-loop approval cards
Bots draft; the human decides. Work waiting on the human arrives as a decision card with a few clear options, and every post or reply draft is its own card that publishes only when the human taps approve. Site changes stay on a preview deployment until the human approves production.

### 5. Quiet-when-unchanged routines
A scheduled routine that finds nothing new stays silent instead of sending a "no change" message. That keeps the human's attention for real results and saves tokens. Routines also report a missing source rather than guessing.

### 6. Fresh data and dated sources
Charts, tables, and replies use the latest available print for every cited metric, and every number carries its source and date. The chart script in [`examples/fred_macro_chart.py`](./examples/fred_macro_chart.py) shows the pattern: pull the public series, plot it, and print the source and pull date.

## Release path

1. A bot builds or updates the work.
2. The build is reviewed before release.
3. The result is staged on a preview (for sites) or prepared as a draft (for posts).
4. The human reviews an approval card and approves, edits, or rejects.
5. Only then is it promoted, posted, or published.
