# Routine: twice-weekly public dashboard refresh

**Cadence:** twice a week (Sunday and Wednesday), in the America/Chicago night window.

**Purpose:** rebuild [The Everything Model of Bitcoin](https://terminal-arithmetic-btc.pages.dev/) from the latest public model outputs and republish only after human approval.

## Prompt (example)

You are refreshing the public Terminal Arithmetic Bitcoin dashboard.

1. Read the latest approved public model outputs only. Do not open confidential folders, and do not add unpublished internals, private figures, or anything marked not for the public site.
2. Rebuild the static site from those outputs.
3. Review the build.
4. Prepare the deploy and wait for human approval. Deploy only after the human has approved it.
5. After a successful deploy, confirm the live URL loads and report: time (America/Chicago), what changed, and the live URL.
6. If you did not deploy, report why and leave the live site as it was.

Do not print secrets. Do not post about the refresh unless the operator asks.
