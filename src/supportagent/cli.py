"""Command line: route one ticket (intent + reply), or run the eval."""

from __future__ import annotations

import sys

import typer

from supportagent.evaluate import run_eval
from supportagent.gate import check_gate
from supportagent.route import route

app = typer.Typer(add_completion=False, help="Route a support ticket to a KB article and draft a reply.")


@app.callback()
def main() -> None:
    """Keyless support ticket router."""


@app.command()
def reply(text: str) -> None:
    """Classify a ticket and print the intent, article, and drafted reply."""
    r = route(text)
    typer.echo(f"intent:  {r.intent}")
    typer.echo(f"article: {r.article_id or '(route to human)'}")
    typer.echo(f"reply:   {r.reply}")


@app.command()
def eval(check: bool = False) -> None:
    """Score routing accuracy over the labelled tickets."""
    report = run_eval()
    gate = check_gate(report)
    typer.echo(gate.reason)
    if check:
        typer.echo(f"GATE: {'PASS' if gate.passed else 'FAIL'}")
        if not gate.passed:
            sys.exit(1)


if __name__ == "__main__":
    app()
