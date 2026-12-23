# ROI inputs

Each number is sourced or marked "estimate". Figures marked "search result" came from a search summary and were not opened at source.

| Input | Value | Source / status |
|---|---|---|
| IndiGo domestic passengers per month | 77.30 lakh (Sep 2026) | DGCA data via Business Today, 27 Oct 2026 |
| IndiGo load factor | 81.1% (Sep 2026) | DGCA data via Business Today, 27 Oct 2026 |
| IndiGo cancellation rate | 0.33% (Aug 2026), 0.20% (Jun 2026) | DGCA data, search result |
| Crisis month | 9.65% (Dec 2025) | DGCA data, search result |
| Passengers hit in a normal month | about 25,500 | Estimate: 77.30 lakh x 0.33%. Mixes Sep passengers with the Aug rate |
| Passengers per flight | about 146 | Estimate: 180 seats (assumed) x 81.1% |
| Cancelled flights per month | about 175 | Estimate: 25,500 / 146 |
| Human seat cost | Rs 40,000 to 80,000 per seat per month | Acefone (vendor) 50-seat estimate of Rs 20 to 40 lakh per month, search result |
| Human cost per minute | about Rs 9.50 | Estimate: Rs 60,000 / 6,336 talk minutes (22 days x 8 h x 60% on calls, assumed) |
| Parallel calls | 10 by default for paid users, more on higher tiers | Bolna docs, search result |
| Average call duration | TO MEASURE | Bolna Call History |
| Agent cost per minute | TO MEASURE | Bolna agent header |

## DGCA rules (CAR Section 3, Series M, Part IV)

Text read from Rev. 3 (27 Feb 2019). Rev. 4 (2023) is reported to be the current one, so check it before quoting amounts as current.

- Para 3.3.1: tell the passenger at least two weeks before. Between two weeks and 24 hours before departure, offer an alternate flight or a refund, as the passenger accepts.
- Para 3.3.2: if not informed in time, give an acceptable alternate flight, or a full refund plus compensation. The compensation is up to Rs 5,000 (block time up to 1 hour), Rs 7,500 (1 to 2 hours) or Rs 10,000 (over 2 hours), or basic fare plus fuel charge if that is less.
- Para 3.3.4: no compensation for extraordinary circumstances. Paras 1.4 and 1.5 include weather and air traffic control.

Pitch point: informing passengers more than 24 hours before departure matters under this rule. A fast outbound agent helps the airline do that.

This rule covers passenger rights, not calling. Calling rules come from TRAI (number series, DND).
