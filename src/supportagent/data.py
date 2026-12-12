"""Labelled support tickets: text with the true intent and KB article.

Includes a vague ticket that should route to a human (article None) and a tie-break
case ("an error on the billing page") the keyword scorer is expected to mis-route.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Ticket:
    text: str
    intent: str
    article_id: str | None


CASES: tuple[Ticket, ...] = (
    Ticket("I don't understand a charge on my latest invoice.", "billing", "billing"),
    Ticket("I can't log in, I think I'm locked out of my account.", "password_reset", "password"),
    Ticket("The app keeps crashing with an error when I upload a file.", "bug_report", "bug"),
    Ticket("I'd like a refund, I was double charged last week.", "refund", "refund"),
    Ticket("How do I cancel my subscription?", "cancel_account", "cancel"),
    Ticket("Can I export my data to a CSV file?", "how_to", "export"),
    Ticket("Where is my order? I need the tracking number.", "shipping", "shipping"),
    Ticket("I want to close my account and unsubscribe from everything.", "cancel_account", "cancel"),
    Ticket("How do I reset my password?", "password_reset", "password"),
    Ticket("Hi, I have a general question about your company.", "other", None),
    # tie-break ambiguity: scores 'error' (bug) and 'billing' equally; resolves to billing (documented miss)
    Ticket("I keep getting an error on the billing page.", "bug_report", "bug"),
)
