"""A small knowledge base. Each article owns an intent, trigger keywords, and a reply body."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Article:
    aid: str
    intent: str
    title: str
    keywords: tuple[str, ...]
    body: str


ARTICLES: tuple[Article, ...] = (
    Article(
        "billing",
        "billing",
        "Understanding your invoice",
        ("invoice", "charge", "charged", "billing", "payment", "card", "subscription fee"),
        "You can view every charge under Settings → Billing, where each line is itemised.",
    ),
    Article(
        "password",
        "password_reset",
        "Resetting your password",
        ("password", "reset", "log in", "login", "locked out", "can't sign in", "cannot sign in"),
        "Use the 'Forgot password' link on the sign-in page; the reset email arrives within a few minutes.",
    ),
    Article(
        "bug",
        "bug_report",
        "Reporting a bug",
        (
            "bug",
            "crash",
            "crashes",
            "crashing",
            "crashed",
            "error",
            "broken",
            "not working",
            "exception",
            "stack trace",
        ),
        "Please share the steps to reproduce and a screenshot; we will file it with engineering.",
    ),
    Article(
        "refund",
        "refund",
        "Requesting a refund",
        ("refund", "money back", "reimburse", "charged twice", "double charged"),
        "Refunds are issued to the original payment method within 5–10 business days once approved.",
    ),
    Article(
        "cancel",
        "cancel_account",
        "Cancelling your account",
        ("cancel", "close account", "delete account", "unsubscribe", "close my account"),
        "You can cancel anytime under Settings → Account → Close account; access continues until period end.",
    ),
    Article(
        "export",
        "how_to",
        "Exporting your data",
        ("export", "download data", "csv", "download my data", "backup"),
        "Go to Settings → Data → Export to download a CSV of your account data.",
    ),
    Article(
        "shipping",
        "shipping",
        "Tracking your order",
        ("order", "tracking", "delivery", "shipping", "where is my order", "shipped"),
        "Your tracking link is in the shipping confirmation email and under Orders → Track.",
    ),
)

FALLBACK_INTENT = "other"


def by_id(aid: str) -> Article | None:
    return next((a for a in ARTICLES if a.aid == aid), None)
