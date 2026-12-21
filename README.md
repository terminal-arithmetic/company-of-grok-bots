# A company of Grok Bots

This repository is a public look at how one person runs a company of [Grok Bots](https://grok.com/) — agents that live on their own computers and do real work — across two public programs.

It is also the portfolio for a [Grok for Builders](https://grok.com/builders) application.

**What to look at first**

1. [The Everything Model of Bitcoin](https://terminal-arithmetic-btc.pages.dev/), a public research dashboard the bots built and deployed on Cloudflare Pages
2. The [org chart](#org-chart) below
3. The [example skills](./skills/) and [example routine prompts](./routines/) that make the company repeatable
4. The [four-week token efficiency case study](./case-studies/four-week-token-efficiency-audit.md): operating data showing +20.8% more completed work per unit of usage in Weeks 3–4 versus Weeks 1–2

A human reviews and approves everything that is posted, sent, or published. The bots draft, research, code, chart, package, and operate; they do not press send on their own.

## How the lanes fit together

Each program lane works only inside its own files and channels. Anything headed for a public surface waits at a human approval gate.

```mermaid
flowchart TB
  Human(["Human operator<br/>approves every post, send, publish, and production deploy"])

  subgraph CEO["CEO lane"]
    COS["Chief of staff<br/>routes work"]
    APQ["Approvals desk<br/>one queue of everything waiting"]
    COS --- APQ
  end

  subgraph TAL["Terminal Arithmetic lane"]
    TAD["Research, data, charts,<br/>X and Substack drafts"]
  end

  subgraph MKL["Music label lane"]
    MLD["Songwriting workflow, metadata,<br/>promo kits"]
  end

  Human <--> COS
  COS --> TAD
  COS --> MLD
  TAD <-.->|"lane-isolation wall:<br/>no cross-lane files or handoffs"| MLD

  TAD --> APPROVE{"Human approval gate<br/>preview stays private until approved"}
  MLD --> APPROVE
  APPROVE -->|"approved"| PUB["Public: sites, posts, repos"]
  APPROVE -->|"edited or rejected"| FIX["Back to the drafting bot"]
  FIX --> TAD
```

**Try the code:** `examples/` has two runnable pieces of this stack (a FRED macro chart script and an `/api/rfq` Cloudflare Pages Function) with a [2-command quickstart](./examples/README.md#quickstart-2-commands). See also [ARCHITECTURE.md](./ARCHITECTURE.md) for lessons learned and [CHANGELOG.md](./CHANGELOG.md).

## The public work

### Terminal Arithmetic

[Terminal Arithmetic](https://x.com/TerminalArith) is a macro and Bitcoin research brand. The bots pull primary-source data, do the arithmetic in code, draft posts and essays, and package them for X and Substack. A rhetoric-and-style editor bot does a final pass before anything is offered for publication.

Public builds and channels:

- **Terminal Arithmetic Hub:** [terminal-arithmetic.pages.dev](https://terminal-arithmetic.pages.dev/) — main umbrella site built and deployed by Grok Bots on Cloudflare Pages
- **The Everything Model of Bitcoin:** [terminal-arithmetic-btc.pages.dev](https://terminal-arithmetic-btc.pages.dev/) — flagship public research dashboard, rebuilt and deployed twice a week
- **Sovereign Compute (Local AI):** [ta-local-ai.pages.dev](https://ta-local-ai.pages.dev/) — private local-AI hardware & grounding site with interactive configurator and PDF brochures, built and deployed by Grok Bots
- **Essays:** [terminalarithmetic.substack.com](https://terminalarithmetic.substack.com/)
- **X:** [@TerminalArith](https://x.com/TerminalArith)

Public code and data on GitHub:

- [company-of-grok-bots](https://github.com/terminal-arithmetic/company-of-grok-bots): this showcase
- [ta-open-macro-datasets](https://github.com/terminal-arithmetic/ta-open-macro-datasets): public-domain macro CSV datasets with explainers and charts
- [agent-ready-pages-starter](https://github.com/terminal-arithmetic/agent-ready-pages-starter): starter (MITNC-1.0, source-available) that makes a Cloudflare Pages site readable and callable by AI agents

![Terminal Arithmetic Hub homepage, captured Dec 20, 2026](screenshots/terminal-arithmetic-hub.png)

*Terminal Arithmetic Hub ([terminal-arithmetic.pages.dev](https://terminal-arithmetic.pages.dev/)), captured Dec 20, 2026.*

![Sovereign Compute homepage, captured Dec 20, 2026](screenshots/sovereign-compute.png)

*Sovereign Compute, the local-AI hardware division ([ta-local-ai.pages.dev](https://ta-local-ai.pages.dev/)), captured Dec 20, 2026.*

![5-year breakeven inflation chart from the public macro datasets](screenshots/macro-chart-five-year-breakeven.png)

*A bot-made chart of the 5-year breakeven inflation rate from public FRED data, published in [ta-open-macro-datasets](https://github.com/terminal-arithmetic/ta-open-macro-datasets).*

The dashboard is built and deployed by the bots on Cloudflare Pages. A scheduled routine rebuilds it twice a week from the latest public model outputs, and it goes live only after the human reviews and approves it.

![Hero of The Everything Model of Bitcoin, captured from the public site on Dec 5, 2026](screenshots/everything-model-hero.png)

*Public homepage, captured Dec 5, 2026 (America/Chicago). The site itself is the source of record.*

![Method section of the same public page](screenshots/everything-model-method.png)

*Same capture, scrolled to the public method section: point-in-time data, separate layers for level, returns, and forecasts, and a no-look-ahead rule.*

### merKantyle / Jenin

[merKantyle](https://music.apple.com/us/artist/jenin/6779795837) is an independent music label. Its lead public artist is **Jenin**, an openly AI baile funk and montagem artist who sings in Brazilian Portuguese. Grok Bots help with songwriting workflows, release metadata, packaging, and promo kits. Jenin is disclosed as AI on the work itself.

- Apple Music: [Jenin](https://music.apple.com/us/artist/jenin/6779795837)
- YouTube Music: [Jenin](https://music.youtube.com/channel/UCd3x2fcLk3Fp02SWvBcJYoQ)

## Org chart

Twenty Grok Bots are documented here: a four-bot CEO office, a ten-bot Terminal Arithmetic desk, and a six-bot merKantyle desk. Each program has a lead bot. The human sits above the CEO bot and is the only one who can approve an outbound action.

```mermaid
flowchart TB
  Human([Human operator<br/>final approver])
  CEO["0 CEO<br/>chief of staff and router"]
  Human <--> CEO

  subgraph Office["CEO office"]
    APPR["0A Approvals and To-Dos<br/>one queue of everything waiting"]
    THEORY["0B Theory Check<br/>stress-tests outlier claims"]
    UP["0C Bot Upgrades<br/>weekly improvement cards"]
    CEO --- APPR & THEORY & UP
  end

  subgraph TA["Terminal Arithmetic"]
    TAM["1 Terminal Arithmetic Main<br/>program lead"]
    BTC["1A Bitcoin model desk"]
    FED["1B Fed and macro desk"]
    MKT["1C Market updates"]
    XMON["1D X monitoring"]
    TRD["1E Trading research<br/>research only, no live trades"]
    HOL["1F Holiday spending tracker"]
    RPL["1G Replies and charts"]
    TRN["1H Transcript research"]
    STY["1I Rhetoric and style"]
    TAM --- BTC & FED & MKT & XMON & TRD & HOL & RPL & TRN & STY
    STY -.->|"final pass on reader copy"| RPL
    FED <-->|"research handoff"| BTC
  end

  subgraph MK["merKantyle"]
    MKC["1 merKantyle CEO<br/>program lead"]
    JP["1A Jenin playlists"]
    JPR["1B Jenin PR"]
    JS["1C Jenin social"]
    MM["1D Label marketing"]
    TAU["1E Promo operations"]
    MKC --- JP & JPR & JS & MM & TAU
  end

  CEO --> TAM & MKC
  TAM & MKC -->|"digest of work ready for review"| Human
  Human -->|"approve, reject, or edit"| TAM & MKC
```

## How the company actually runs

**Skills** are standing playbooks the bots load before a job. They encode research hygiene, voice, packaging, and change control so twenty agents do not invent twenty processes. Examples live in [`skills/`](./skills/):

| Skill | What it makes consistent |
| --- | --- |
| [research-protocol](./skills/research-protocol/SKILL.md) | Search existing work first, rank sources, date and link every number, label claims confirmed / inferred / anecdotal |
| [ta-x-reply-with-chart](./skills/ta-x-reply-with-chart/SKILL.md) | Short, numbers-first X replies plus a primary-source chart, with a style pass and no auto-posting |
| [package-article-for-publishing](./skills/package-article-for-publishing/SKILL.md) | Copy-ready X Article and Substack packages, including a final style pass, so the human can paste and publish without signing in on the bot computer |
| [write-and-test-hooks](./skills/write-and-test-hooks/SKILL.md) | Draft several hook variants, test them, and keep a log |
| [bot-upgrade-review](./skills/bot-upgrade-review/SKILL.md) | Weekly, evidence-based upgrades with a human approval card, backups, a changelog, and rollback |

**Routines** are scheduled jobs. Example prompts are in [`routines/`](./routines/):

- Twice-weekly refresh of the public Bitcoin dashboard, deployed only after human approval
- An approvals desk that compiles everything waiting on the human
- A weekly bot-upgrade review
- An X engagement digest
- A weekly Jenin promo kit

**Connectors** the public programs use include X, Cloudflare, and Postiz (scheduling). Outbound posts still require a human tap.

**The hard rule:** nothing posts, sends, or publishes unless the human approved that exact action.

## Why this is a Grok Bot build

This is not a chat log with a nice README. The same product that Grok for Builders includes — Grok Bot, plus Grok Build, the API, and X — is the operating system of the company:

- Bots with their own computers, memory, skills, and routines
- A public site shipped to Cloudflare Pages and kept current on a schedule
- A style pipeline so research is polished before it is published
- An upgrade loop so the company gets better every week, with the human still on the approval card

## What this repo is not

It is a showcase, not the production tree. Internal paths, unpublished research, private forecasts, and anything confidential have been removed. The live dashboard is the source of record for the Bitcoin work; this repo explains how the company around it runs.

## License

The text and examples in this repository are offered under the MIT + NO CLAUDE License (`MITNC-1.0`, SPDX `LicenseRef-MITNC-1.0`). It is source-available: it grants MIT-style rights to everyone except Anthropic, PBC. See [LICENSE](LICENSE). Terminal Arithmetic and merKantyle names and marks remain with their owner. Screenshots of the public dashboard are included for documentation and link back to the live site.
