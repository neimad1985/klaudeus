import re
import urllib.request
from itertools import takewhile

import typer

from klaudeus.core.hook.event import HookEventName

_HOOKS_PAGE_URL = "https://code.claude.com/docs/en/hooks.md"
_EVENT_TABLE_HEADER = "| Event | When it fires |"
_EVENT_TABLE_ROW = re.compile(r"\| `(?P<event_name>[A-Za-z]+)` \|.*\|")

app = typer.Typer(
    add_completion=False,
    context_settings={"help_option_names": ["-h", "--help"]},
)


@app.command(
    help="Fail if HookEventName diverges from the event table of the official Claude Code hooks page."
)
def check_official_events() -> None:
    published = _published_event_names()
    declared = {event_name.value for event_name in HookEventName}
    gaps = [
        f"{label}: {', '.join(sorted(event_names))}"
        for label, event_names in (("missing", published - declared), ("obsolete", declared - published))
        if event_names
    ]
    if gaps:
        typer.echo(f"HookEventName diverges from {_HOOKS_PAGE_URL}", err=True)
        typer.echo("\n".join(gaps), err=True)
        raise typer.Exit(1)


def _published_event_names() -> set[str]:
    request = urllib.request.Request(_HOOKS_PAGE_URL, headers={"User-Agent": "klaudeus"})
    with urllib.request.urlopen(request, timeout=30) as response:
        lines = response.read().decode("utf-8").splitlines()
    rows = takewhile(lambda line: line.startswith("|"), lines[lines.index(_EVENT_TABLE_HEADER) + 2 :])
    event_names = set()
    for row in rows:
        row_match = _EVENT_TABLE_ROW.fullmatch(row)
        if row_match is None:
            raise ValueError(f"unexpected event table row: {row}")
        event_names.add(row_match["event_name"])
    return event_names


def main() -> None:
    app()


if __name__ == "__main__":
    main()
