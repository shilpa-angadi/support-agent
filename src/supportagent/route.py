"""Route a ticket: score KB articles by keyword overlap, pick the best, draft a reply.

No model and no embeddings — a phrase that appears in the ticket scores its article.
When nothing matches, the ticket is routed to a human (intent 'other'), rather than
guessing an article.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

from supportagent.kb import ARTICLES, FALLBACK_INTENT, Article


@dataclass(frozen=True)
class Routing:
    intent: str
    article_id: str | None
    score: int
    reply: str


def _score(ticket: str, article: Article) -> int:
    low = ticket.lower()
    # whole-phrase, word-boundary match so "charge" does not also fire on "charged"
    return sum(1 for kw in article.keywords if re.search(rf"\b{re.escape(kw)}\b", low))


def _best(ticket: str) -> tuple[Article | None, int]:
    best: Article | None = None
    best_score = 0
    for article in ARTICLES:
        s = _score(ticket, article)
        if s > best_score:
            best, best_score = article, s
    return best, best_score


def route(ticket: str) -> Routing:
    article, score = _best(ticket)
    if article is None:
        return Routing(
            intent=FALLBACK_INTENT,
            article_id=None,
            score=0,
            reply="Thanks for reaching out — a support specialist will follow up shortly.",
        )
    reply = f"Thanks for reaching out about {article.title.lower()}. {article.body}"
    return Routing(intent=article.intent, article_id=article.aid, score=score, reply=reply)
