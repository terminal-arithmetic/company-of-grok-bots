# Case study: four weeks of token efficiency

*Terminal Arithmetic multi-agent operations case study. Data window: Nov 23 – Dec 21, 2026 (UTC days; Dec 21 partial through about 9:55 AM CT). Prepared Dec 21, 2026.*

![4-Week Token Usage Efficiency: Rolling 3-Day Window](assets/four-week-token-efficiency-rolling3d.png)

*Rolling 3-day completed tasks per 1% of 30-day usage share, Nov 23 – Dec 21, 2026. Panel B shows the two inputs behind the ratio: rolling 3-day completed tasks and rolling 3-day usage share.*

## Essential questions and verdicts

| # | Question | Verdict |
| --- | --- | --- |
| 1 | Did the company of bots deliver more completed work per unit of usage in the second half of the window than in the first? | **Yes.** Weeks 3–4 averaged 23.35 completed tasks per 1% of usage share, up **20.8%** from 19.33 in Weeks 1–2. |
| 2 | Was the Dec 11–12 peak of 43.40 tasks per 1% a lasting jump of more than double? | **No.** It was partly a rationing effect: heavy builds were paused ahead of the weekly usage reset, so usage fell faster than deliveries. |
| 3 | Did the gain hold once full-scale work resumed? | **Mostly yes.** Week 4 held **22.20** tasks per 1%, **15.1%** above Week 2 (19.29), while shipping 80% more media files on 21.5% less usage. |
| 4 | Does the result depend on how days reported as "<1%" usage are counted, or on how burst deliveries are merged? | **No.** Across those checks the Weeks 3–4 gain stays between **+18.6% and +21.4%**. |

## Executive summary

Over four weeks, the fleet's output per unit of usage rose by about a fifth. In Weeks 3–4 (Dec 7–20) it completed 1,179 tasks on 50.5% of usage share, or 23.35 tasks per 1%. In Weeks 1–2 (Nov 23 – Dec 6) it completed 947 tasks on 49.0%, or 19.33 tasks per 1%. That is **24.5% more completed tasks on 3.1% more usage**.

The headline needs one qualification. The rolling 3-day ratio peaked at **43.40 tasks per 1%** on Dec 11, more than double the Weeks 1–2 average. That peak did not last, and it should not be read as a permanent gain. After a three-day stretch that used 26% of the usage share, heavy builds were held back until the next weekly usage reset. Daily usage fell to 1–2% while scheduled routines and short requests kept delivering. The numerator held up while the denominator shrank, so the ratio spiked.

The durable result is Week 4 (Dec 14–20). Full-scale work had resumed, including a single-day burst of 8% usage and 159 tasks on Dec 15. Week 4 still averaged **22.20 tasks per 1%**, 15.1% above Week 2. It also delivered **126 media files against 70 in Week 2 (+80%)**, or 4.94 media files per 1% against 2.15 (+130%), on **21.5% less usage** (25.5% against 32.5%).

## Weekly breakdown

Weeks are seven full UTC days. Efficiency is completed tasks divided by usage share in percentage points. Days reported only as "<1%" are counted at 0.50%.

| Week (UTC) | Completed tasks | Media files | Usage share | Tasks per 1% | Media files per 1% | Usage mix: chats / bot activity / routines |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| Week 1 (Nov 23–29) | 320 | 68 | 16.5% | **19.39** | 4.12 | 12.0 / 5.0 / 1.8 |
| Week 2 (Nov 30 – Dec 6) | 627 | 70 | 32.5% | **19.29** | 2.15 | 19.0 / 13.2 / 1.8 |
| Week 3 (Dec 7–13) | 613 | 71 | 25.0% | **24.52** | 2.84 | 13.5 / 7.0 / 6.2 |
| Week 4 (Dec 14–20) | 566 | 126 | 25.5% | **22.20** | 4.94 | 10.5 / 10.0 / 6.5 |
| *Dec 21 (partial)* | *61* | *9* | *2.0%* | *23.82 (rolling 3-day)* | — | *1.0 / <1 / 1.0* |
| **Weeks 1–2** | **947** | **138** | **49.0%** | **19.33** | **2.82** | — |
| **Weeks 3–4** | **1,179** | **197** | **50.5%** | **23.35** | **3.90** | — |

The usage mix columns are the platform's own breakdown of usage by activity type, in percentage points of usage share. Components reported as "<1%" are counted at 0.25%, so the three columns need not add up to the week's total.

## Rolling 3-day inflections

Each rolling value covers the named day and the two days before it.

| Window ending | Rolling 3-day tasks | Rolling 3-day usage | Tasks per 1% | What was happening |
| --- | ---: | ---: | ---: | --- |
| Dec 1 | 66 | 4.0% | 16.50 | Early build-out; low output |
| Dec 5 | 281 | 12.0% | 23.42 | Steady production |
| Dec 6 | 353 | 20.0% | 17.65 | Heaviest single day: 12% usage, 198 tasks |
| Dec 7 | 419 | 24.0% | **17.46** | Exploration trough begins |
| Dec 8 | 460 | 26.0% | 17.69 | Peak 3-day usage of the window |
| Dec 10 | 297 | 11.0% | 27.00 | Usage falls faster than deliveries |
| Dec 11 | 217 | 5.0% | **43.40** | Rationing peak |
| Dec 12 | 173 | 4.0% | 43.25 | Rationing peak continues |
| Dec 13 | 191 | 7.0% | 27.29 | Heavy work resumes after the weekly usage reset |
| Dec 15 | 351 | 16.0% | 21.94 | Week 4 burst day |
| Dec 18 | 251 | 11.0% | 22.82 | Plateau |
| Dec 20 | 149 | 7.5% | 19.87 | Quieter weekend |
| *Dec 21 (partial)* | *131* | *5.5%* | *23.82* | *Partial day* |

## Sensitivity checks

Three days in the window were reported only as "<1%" usage: Nov 29, Nov 30, and Dec 19. The base case counts each at 0.50%. The burst check merges deliveries within 30 seconds instead of 10.

| Check | Weeks 1–2 tasks per 1% | Weeks 3–4 tasks per 1% | Gain |
| --- | ---: | ---: | ---: |
| Base: "<1%" days at 0.50%, 10 s burst merge | 19.33 | 23.35 | **+20.8%** |
| "<1%" days at 0.25% | 19.53 | 23.46 | +20.2% |
| "<1%" days at 0.75% | 19.13 | 23.23 | +21.4% |
| 30 s burst merge, "<1%" days at 0.50% | 18.06 | 21.52 | +19.2% |
| 30 s burst merge, "<1%" days at 0.25% | 18.25 | 21.63 | +18.6% |
| 30 s burst merge, "<1%" days at 0.75% | 17.88 | 21.42 | +19.8% |

Under every check, Weeks 3–4 beat Weeks 1–2 by at least 18.6%. The direction of the result does not depend on either counting choice.

## What drove the trend

**1. A heavy exploration trough (Dec 6–8).** Rolling 3-day usage peaked at 26.0%. Dec 6 alone used 12% (7% chats, 5% bot activity) while launching new multi-asset research models, running 224 lead-lag tests, and setting up the initial research base. Exploratory builds spend many tokens per finished delivery. Rolling efficiency fell to 17.46–17.69, the low of the window apart from Dec 1.

**2. Post-burn rationing and new operating rules (Dec 9–12).** After the 26% burn, heavy builds were paused until the weekly usage reset. At the same time, fleet-wide operating rules took effect on Dec 9: work routed through one chief-of-staff relay, short structured handoff briefs instead of long re-explanations, and routines that stay quiet when nothing changed and report a missing source instead of guessing. Daily usage dropped to 1–2%, yet deliveries continued at 28–88 tasks a day. That mix, not a lasting doubling of productivity, produced the 43.40 peak.

**3. A shift from ad-hoc chat to routines and playbooks (Weeks 3–4).** Routine usage rose from about 1.8% a week in Weeks 1–2 to 6.2–6.5% a week in Weeks 3–4, more than triple. Ad-hoc chat usage fell 45%, from 19.0% in Week 2 to 10.5% in Week 4. Writing recurring work down as skills and scheduling it as routines cut repeated prompting and rework.

**4. A durable Week 4 plateau on heavier deliverables (Dec 14–20).** Week 4 shipped multi-page Cloudflare sites, a long-form multi-chapter manuscript, and 126 media files, including charts, short chart videos, and publishing packages. It did this on 21.5% less usage than Week 2, at 22.20 tasks per 1%. The gain survived the return of large jobs, which is the evidence that matters most.

## Methodology

- **Usage share.** Daily figures come from the platform's 30-day usage report (Nov 21 – Dec 21, 2026, UTC), which reports each day's share of the usage allowance in whole percentage points. Days shown as "<1%" are counted at 0.50%, with 0.25% and 0.75% tested as bounds.
- **Completed tasks.** A completed task is a distinct, substantive delivery from an assistant to the main chat: at least 180 characters, or any delivery with media attached. Relays between bots, onboarding greetings, and short acknowledgements or status pings are excluded. Deliveries within 10 seconds of each other are merged into one task (30 seconds in the sensitivity check). The delivery ledger holds 6,521 messages and 402 media files, aligned to UTC days. Message timestamps were used rather than file modification times, which avoids undercounting from later file copies and from dates missing in early file names.
- **Media files.** Charts, images, videos, and packaged files delivered to the chat, counted per UTC day.
- **Efficiency.** Completed tasks divided by usage share in percentage points, computed on weekly totals and on rolling 3-day totals. Half-window figures pool the two weeks' tasks and usage before dividing.
- **Spot checks.** Daily counts were checked by hand against the ledger for Nov 23, Dec 6, Dec 15, and Dec 20.
- **Data.** The daily and rolling series is published alongside this note as [four-week-token-efficiency-daily.csv](./four-week-token-efficiency-daily.csv).

## Limitations

- **Usage is coarse.** The platform reports usage in whole percentage points, so any single day carries rounding error of up to half a point. Weekly and 3-day totals reduce that error but do not remove it.
- **A task is not a unit of value.** A short chart delivery and a multi-page site each count as one task. Media counts partly offset this, but the metric measures throughput, not quality or difficulty.
- **One fleet, four weeks, no control group.** Several changes landed together: rationing, new rules, and more routines. The data shows that efficiency rose and when; it cannot assign an exact share of the gain to each cause.
- **The Dec 11–12 peak is a mix effect.** Ratios rise when the denominator falls. Read peaks against Panel B, which plots tasks and usage separately.
- **Dec 21 is partial** and is excluded from the weekly comparison.

## Practical takeaways for multi-agent operators

1. **Measure output per unit of usage, and plot the inputs separately.** A ratio alone can flatter a quiet week. Panel B shows whether a rise came from more output or from less usage.
2. **Treat exploration as a cost center and label it.** The Dec 6–8 trough was the price of launching new models and research. Expect lower efficiency during exploration, and judge it on what it enables later.
3. **Route work through one coordinator with short briefs.** The [org chart](../README.md#org-chart) puts a chief of staff between the human and the program leads. A short, structured handoff brief (outcome, inputs, constraints, done-when) replaces re-sending long context.
4. **Turn repeated requests into skills and routines.** The shift toward [skills](../skills/) and [routines](../routines/) lines up with the drop in ad-hoc chat usage. Write the playbook once, then run it on a schedule.
5. **Make idle routines silent.** A routine that reports "no change" spends tokens and attention for nothing. See [quiet-when-unchanged routines](../ARCHITECTURE.md#5-quiet-when-unchanged-routines).
6. **Budget usage across the week.** A daily pace check against the weekly allowance lets the fleet slow down before it runs out, as described under [token-budget discipline](../ARCHITECTURE.md#1-token-budget-discipline).
7. **Report the spike and the plateau separately.** The honest number here is the Week 4 plateau of 22.20 tasks per 1%, not the 43.40 peak.

---

*Run the numbers. Follow the logic to the terminus. Then decide.*
