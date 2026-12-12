# support-agent

A **keyless** support-ticket router. It classifies a ticket's **intent**, retrieves the best
**knowledge-base article** by keyword overlap, and drafts a **templated reply** — no model, no
embeddings, deterministic — measured by **routing accuracy** on labelled tickets.

## How it works

Each KB article owns an intent and a set of trigger phrases. A ticket scores each article by
whole-word phrase overlap; the top-scoring article decides the intent and supplies the reply body.
When **nothing matches**, the ticket is routed to a human (intent `other`) rather than forced into a
wrong article.

Intents: `billing` · `password_reset` · `bug_report` · `refund` · `cancel_account` · `how_to` ·
`shipping` · `other`.

## Results

Labelled tickets, measured with `uv run supportagent eval`:

| metric | value |
|--------|-------|
| **routing accuracy** (correct article, incl. "route to human") | **0.909** (10/11) |

Precision of routing matters, so the set includes a **vague ticket** ("a general question about your
company") that correctly routes to a human, and one **documented miss**:

- **"I keep getting an error on the billing page"** scores `error` (bug) and `billing` equally; the tie
  resolves to the earlier article (billing), mis-routing a bug report. A genuine two-topic ticket that
  keyword overlap alone can't disambiguate.

### A bug the eval caught

The first version used substring matching, so billing's `charge` also fired on "char**ged**" and a
refund ticket ("double charged") mis-routed to billing. The fix was **word-boundary matching**, so
`charge` no longer matches `charged`; a regression test locks it in.

## Run it

```bash
uv sync
uv run supportagent reply "I can't log in, I'm locked out"
uv run supportagent eval --check    # the CI gate (accuracy floor 0.85)
```

## Scope and honesty

- **Keyword retrieval, not semantics.** Genuine ties (error-on-billing) are mis-routed; a model or
  embeddings would disambiguate, at the cost of keys — out of scope here.
- **Abstention is deliberate.** `other` routes to a human instead of guessing.
- **Small synthetic KB and ticket set.** The accuracy reflects these, not an arbitrary support inbox.
