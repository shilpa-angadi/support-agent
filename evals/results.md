# Results — support ticket routing

**Router:** `supportagent.route.route` (keyword overlap over a small KB, keyless). **Data:** 11 labelled
tickets (`supportagent.data.CASES`), including a vague ticket and a tie-break case. **Scored on** the
retrieved article id (None == route to human). Deterministic.

| metric | value |
|--------|-------|
| routing accuracy | 0.909 (10/11) |
| intent accuracy | 0.909 (10/11) |

## The one miss, and the abstention

- **miss:** "I keep getting an error on the billing page" ties `error` (bug) and `billing`; the earlier
  article wins, mis-routing a bug report to billing. Keyword overlap alone cannot disambiguate a
  genuine two-topic ticket.
- **correct abstention:** "a general question about your company" matches nothing and routes to a human.

A regression test guards the substring bug found during development (billing's `charge` once fired on
"charged" and stole a refund ticket; word-boundary matching fixed it).

## Gate

`supportagent eval --check` requires routing accuracy >= 0.85 (below the measured 0.909). Current: PASS.
