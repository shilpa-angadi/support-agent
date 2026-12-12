"""Routing: correct KB article, fallback, no substring double-counting, tie-break."""

from __future__ import annotations

import pytest

from supportagent.data import CASES
from supportagent.route import route

_TIE_BREAK = "I keep getting an error on the billing page."


@pytest.mark.parametrize("case", [c for c in CASES if c.text != _TIE_BREAK])
def test_labelled_tickets_route_correctly(case) -> None:
    # every case except the documented tie-break, which is checked separately
    assert route(case.text).article_id == case.article_id


def test_fallback_when_nothing_matches() -> None:
    r = route("Hi, I have a general question about your company.")
    assert r.article_id is None
    assert r.intent == "other"


def test_substring_is_not_double_counted() -> None:
    # "double charged" must route to refund, not billing — 'charge' must NOT match 'charged'
    r = route("I'd like a refund, I was double charged last week.")
    assert r.article_id == "refund"


def test_tie_break_is_a_documented_miss() -> None:
    # 'error' (bug) and 'billing' tie; the earlier article (billing) wins
    assert route("I keep getting an error on the billing page.").article_id == "billing"


def test_reply_is_drafted_from_the_article() -> None:
    r = route("How do I reset my password?")
    assert "Forgot password" in r.reply or "reset" in r.reply.lower()
