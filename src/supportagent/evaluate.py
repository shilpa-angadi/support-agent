"""Score routing: did each ticket go to the correct KB article (or to a human)?"""

from __future__ import annotations

from dataclasses import dataclass

from supportagent.data import CASES
from supportagent.route import route


@dataclass(frozen=True)
class Outcome:
    text: str
    gold_article: str | None
    pred_article: str | None
    gold_intent: str
    pred_intent: str

    @property
    def article_ok(self) -> bool:
        return self.gold_article == self.pred_article

    @property
    def intent_ok(self) -> bool:
        return self.gold_intent == self.pred_intent


@dataclass(frozen=True)
class EvalReport:
    outcomes: tuple[Outcome, ...]

    @property
    def n(self) -> int:
        return len(self.outcomes)

    @property
    def article_accuracy(self) -> float:
        return sum(o.article_ok for o in self.outcomes) / self.n if self.n else 0.0

    @property
    def intent_accuracy(self) -> float:
        return sum(o.intent_ok for o in self.outcomes) / self.n if self.n else 0.0

    @property
    def wrong(self) -> tuple[Outcome, ...]:
        return tuple(o for o in self.outcomes if not o.article_ok)


def run_eval() -> EvalReport:
    outcomes = []
    for c in CASES:
        r = route(c.text)
        outcomes.append(Outcome(c.text, c.article_id, r.article_id, c.intent, r.intent))
    return EvalReport(tuple(outcomes))
