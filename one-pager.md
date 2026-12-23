# One-pager: IndiGo flight rebooking agent

**The case:** the agent costs an estimated 43% less per minute than a human. On normal days the saving is small, so the stronger reason to use it is surge days, when thousands of passengers need a call at once.

Mesa School case study. Mock data. Not affiliated with IndiGo.

## Performance

| Measure | Result |
|---|---|
| Typical reply delay per turn | 0.3 to 0.5 s (builder's reading, test calls) |
| Worst reply delay per turn | Under 1 s (builder's reading, test calls) |
| Call length | 3 min 37 s on one real phone booking (13:29, 23 Dec 2026). No average yet |
| Calls resolved without a human | Not measured yet |

Target: every reply within 2.5 seconds.

## Cost

| | Voice agent | Human agent |
|---|---|---|
| Per minute | $0.06, about ₹5.40 | about ₹9.50 (estimate) |
| Per call, 3 minutes (assumed) | ₹16.20 (estimate) | ₹28.50 (estimate) |
| One real call, 3 min 37 s | $0.24, about ₹21.60 | about ₹34.40 for the same time (estimate) |
| Per resolved call | ₹27.60 at 60% resolved, with human backup (estimate) | ₹28.50 (estimate) |

$0.06 is the rate shown in Bolna on 23 December 2026. Rupees assume ₹90 per dollar. The two phone calls checked fit billing by the started minute: 3 min 37 s cost $0.24 and 33 s cost $0.06. The human cost assumes a ₹60,000 monthly seat and 6,336 talk minutes.

## Business case (estimates)

About 25,500 passengers are affected in a normal month. When the agent cannot finish a call, a human handles it again, so that call costs both.

| Calls resolved by the agent | Cost per minute, with human backup | Monthly saving per minute of call length |
|---|---|---|
| 100% | ₹5.40 | about ₹1.05 lakh |
| 60% (pilot target) | ₹9.20 | about ₹7,650 |
| 57% | about ₹9.50 | Break-even |

This assumes one answered call per passenger, and that human and agent calls last equally long. For a 3-minute call that is about ₹23,000 a month at 60% resolved and ₹3.1 lakh at 100%. If setup costs ₹1 lakh (assumption), payback at 60% is about 4.4 months.

## Why surge days matter more

- 9.65% of IndiGo flights were cancelled in December 2025, against 0.33% in August 2026 (DGCA data, from search results).
- Staffing for that peak all year is costly. An agent can make many calls at once, although Bolna's default limit is reported as 10, so a rollout needs a higher tier.
- Telling passengers late can lead to compensation of up to ₹10,000 each, with exceptions such as weather (DGCA rules, 2019 revision; check the current one).

## Main risks

| Risk | What reduces it |
|---|---|
| Wrong booking or refund | Reads the choice back and waits for a clear yes |
| Data shared with the wrong person | Shares nothing until PNR and last name match |
| Invented facts | Rule to use only tool results. One voice test broke this, and a new rule was added |
| Handoff goes to one phone | Transfer reaches a real person (the builder's phone). A support queue is needed before a pilot |

## Ask

A 4-week pilot on one route. Continue if 60% or more of answered calls end in a rebooking or refund with no human, and no action is taken without a clear yes. Because 60% is close to break-even, agree the surge-day value before starting.

Sources: [roi-inputs.md](roi-inputs.md). Tests: [evals/eval-set.csv](evals/eval-set.csv).
