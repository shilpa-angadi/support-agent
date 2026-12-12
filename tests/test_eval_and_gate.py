"""Eval accuracy is stable and the gate enforces a floor."""

from __future__ import annotations

from supportagent.evaluate import EvalReport, Outcome, run_eval
from supportagent.gate import check_gate


def test_accuracy_as_measured() -> None:
    r = run_eval()
    assert r.n == 11
    assert abs(r.article_accuracy - 0.909) < 0.01
    assert [(o.gold_article, o.pred_article) for o in r.wrong] == [("bug", "billing")]


def test_gate_passes_on_measured() -> None:
    assert check_gate(run_eval()).passed


def test_gate_fails_below_floor() -> None:
    weak = EvalReport(tuple(Outcome(f"t{i}", "a", "b", "x", "y") for i in range(10)))
    assert not check_gate(weak).passed
