"""The eval gate. Floor below the measured accuracy; keyword routing mis-handles
genuine ties (an error on the billing page), so the gate does not demand 1.0."""

from __future__ import annotations

from dataclasses import dataclass

from supportagent.evaluate import EvalReport

MIN_ACCURACY = 0.85


@dataclass(frozen=True)
class GateResult:
    passed: bool
    reason: str


def check_gate(report: EvalReport, *, min_accuracy: float = MIN_ACCURACY) -> GateResult:
    passed = report.article_accuracy >= min_accuracy
    wrong = "; ".join(f"{o.gold_article}->{o.pred_article}" for o in report.wrong)
    reason = f"routing accuracy {report.article_accuracy:.3f} (intent {report.intent_accuracy:.3f}) over {report.n}" + (
        f"; misroutes: {wrong}" if wrong else ""
    )
    return GateResult(passed=passed, reason=reason)
