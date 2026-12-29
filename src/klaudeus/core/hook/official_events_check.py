import logging
from dataclasses import dataclass
from typing import Self

import typer

from klaudeus.core.hook.event import HookEventName
from klaudeus.core.hook.official_events import (
    HOOKS_PAGE_URL,
    EventTableMalformedError,
    HooksPageUnreachableError,
    published_event_names,
)

_CHECK_NAME = "Official hook events check"
_FAILURE_EXIT_CODE = 1
_COMMAND_HELP = (
    "Download the hooks page of the official Claude Code documentation,"
    " extract its event names and fail if HookEventName no longer matches them,"
    " listing the missing and obsolete names."
)

_logger = logging.getLogger(__name__)

app = typer.Typer(
    add_completion=False,
    context_settings={"help_option_names": ["-h", "--help"]},
)


@dataclass(frozen=True)
class EventNamesGap:
    missing: frozenset[str]
    obsolete: frozenset[str]

    @classmethod
    def between(cls, published: frozenset[str], declared: frozenset[str]) -> Self:
        return cls(missing=published - declared, obsolete=declared - published)

    def is_empty(self) -> bool:
        return not self.missing and not self.obsolete


def _official_hook_events_gap() -> EventNamesGap:
    declared = frozenset(event_name.value for event_name in HookEventName)
    return EventNamesGap.between(published_event_names(), declared)


def _gap_report(gap: EventNamesGap) -> str:
    report_lines = [
        f"{label}: {', '.join(sorted(event_names))}"
        for label, event_names in (
            ("missing", gap.missing),
            ("obsolete", gap.obsolete),
        )
        if event_names
    ]
    return "\n".join(report_lines)


@app.command(help=_COMMAND_HELP)
def check_official_hook_events() -> None:
    try:
        gap = _official_hook_events_gap()
    except (HooksPageUnreachableError, EventTableMalformedError) as error:
        typer.echo(f"{_CHECK_NAME} failed: {error}", err=True)
        raise typer.Exit(_FAILURE_EXIT_CODE) from error
    except Exception:
        _logger.exception("%s: unexpected error", _CHECK_NAME)
        typer.echo(f"{_CHECK_NAME}: unexpected error, traceback above", err=True)
        raise typer.Exit(_FAILURE_EXIT_CODE) from None
    if not gap.is_empty():
        typer.echo(
            f"HookEventName diverges from {HOOKS_PAGE_URL}\n{_gap_report(gap)}", err=True
        )
        raise typer.Exit(_FAILURE_EXIT_CODE)


def main() -> None:
    app()


if __name__ == "__main__":
    main()
