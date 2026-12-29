import getpass
import os
import tempfile
from datetime import UTC, datetime
from pathlib import Path

from klaudeus.core import transcript
from klaudeus.core.files import create_file_if_absent

_WORKSPACE_DIRPATH = Path(os.environ["CLAUDE_PROJECT_DIR"]) / ".klaudeus"
_WORKSPACE_GITIGNORE_FILEPATH = _WORKSPACE_DIRPATH / ".gitignore"
_IGNORE_EVERYTHING_PATTERN = "*\n"
_TEMP_DIRPATH = Path(tempfile.gettempdir()) / f"klaudeus-{getpass.getuser()}"
_DATE_DIR_FORMAT = "%Y-%m-%d"
_TIME_DIR_FORMAT = "%H-%M-%S%z"


def ensure_session_dir(session_id: str, session_transcript_filepath: Path) -> Path:
    session_dirpath = _find_session_dirpath(session_id)
    if not session_dirpath:
        session_dirpath = _new_session_dirpath(session_id, session_transcript_filepath)
        # `exist_ok` is not redundant with the `if`: a concurrent caller may have created the
        # directory since the lookup
        session_dirpath.mkdir(parents=True, exist_ok=True)
        _WORKSPACE_GITIGNORE_FILEPATH.write_text(_IGNORE_EVERYTHING_PATTERN, encoding="utf-8")
    return session_dirpath


def _find_session_dirpath(session_id: str) -> Path | None:
    return next(_WORKSPACE_DIRPATH.glob(f"*/*/{session_id}"), None)


def _new_session_dirpath(session_id: str, session_transcript_filepath: Path) -> Path:
    _TEMP_DIRPATH.mkdir(mode=0o700, exist_ok=True)
    session_started_at_filepath = _TEMP_DIRPATH / f"session-{session_id}-started-at.txt"
    if session_transcript_filepath.exists():
        session_started_at = transcript.session_started_at(session_transcript_filepath)
    else:
        session_started_at = datetime.now(UTC)
    # Concurrent callers compute different dates, hence different paths: the first one publishes
    # its date, the others read it back, and all return the same path
    created = create_file_if_absent(session_started_at_filepath, session_started_at.isoformat())
    if not created:
        session_started_at = datetime.fromisoformat(session_started_at_filepath.read_text(encoding="utf-8"))
    local_session_started_at = session_started_at.astimezone()
    return (
        _WORKSPACE_DIRPATH
        / local_session_started_at.strftime(_DATE_DIR_FORMAT)
        / local_session_started_at.strftime(_TIME_DIR_FORMAT)
        / session_id
    )
