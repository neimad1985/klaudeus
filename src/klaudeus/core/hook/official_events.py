import re
import urllib.error
import urllib.request
from itertools import takewhile

HOOKS_PAGE_URL = "https://code.claude.com/docs/en/hooks.md"
_HOOKS_PAGE_TIMEOUT_SECONDS = 30
_USER_AGENT = "klaudeus"
_EVENT_TABLE_HEADER = "| Event | When it fires |"
_EVENT_TABLE_SEPARATOR = "| :- | :- |"
_EVENT_TABLE_ROW_PREFIX = "|"
_EVENT_TABLE_ROW = re.compile(r"\| `(?P<event_name>[A-Za-z]+)` \|.*\|")


class HooksPageUnreachableError(Exception):
    pass


class EventTableMalformedError(Exception):
    pass


def published_event_names() -> frozenset[str]:
    return _event_names(_hooks_page())


def _hooks_page() -> str:
    request = urllib.request.Request(
        HOOKS_PAGE_URL, headers={"User-Agent": _USER_AGENT}
    )
    try:
        with urllib.request.urlopen(
            request, timeout=_HOOKS_PAGE_TIMEOUT_SECONDS
        ) as response:
            return bytes(response.read()).decode("utf-8")
    except (urllib.error.URLError, TimeoutError) as error:
        message = f"page {HOOKS_PAGE_URL} unreachable: {error}"
        raise HooksPageUnreachableError(message) from error


def _event_names(hooks_page: str) -> frozenset[str]:
    event_names = frozenset(
        _event_name(row) for row in _event_table_rows(hooks_page.splitlines())
    )
    if not event_names:
        message = "the event table yields no name"
        raise EventTableMalformedError(message)
    return event_names


def _event_table_rows(lines: list[str]) -> list[str]:
    separator_index = _event_table_header_index(lines) + 1
    if lines[separator_index : separator_index + 1] != [_EVENT_TABLE_SEPARATOR]:
        message = (
            f"separator line '{_EVENT_TABLE_SEPARATOR}' missing below the header"
        )
        raise EventTableMalformedError(message)
    return list(takewhile(_is_event_table_row, lines[separator_index + 1 :]))


def _event_table_header_index(lines: list[str]) -> int:
    header_indexes = [
        index for index, line in enumerate(lines) if line == _EVENT_TABLE_HEADER
    ]
    if not header_indexes:
        message = f"header '{_EVENT_TABLE_HEADER}' missing"
        raise EventTableMalformedError(message)
    if len(header_indexes) > 1:
        message = (
            f"header '{_EVENT_TABLE_HEADER}' found {len(header_indexes)} times"
        )
        raise EventTableMalformedError(message)
    return header_indexes[0]


def _is_event_table_row(line: str) -> bool:
    return line.startswith(_EVENT_TABLE_ROW_PREFIX)


def _event_name(row: str) -> str:
    row_match = _EVENT_TABLE_ROW.fullmatch(row)
    if row_match is None:
        message = f"unexpected event table row: {row}"
        raise EventTableMalformedError(message)
    return str(row_match["event_name"])
