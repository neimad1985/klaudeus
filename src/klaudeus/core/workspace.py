import getpass
import os
import tempfile
from datetime import UTC, datetime
from pathlib import Path

from klaudeus.core import transcript
from klaudeus.core.files import read_or_create_file

_WORKSPACE_DIRPATH = Path(os.environ["CLAUDE_PROJECT_DIR"]) / ".klaudeus"
_WORKSPACE_GITIGNORE_FILEPATH = _WORKSPACE_DIRPATH / ".gitignore"
_IGNORE_EVERYTHING_PATTERN = "*\n"
_TEMP_DIRPATH = Path(tempfile.gettempdir()) / f"klaudeus-{getpass.getuser()}"
_DATE_DIR_FORMAT = "%Y-%m-%d"
_TIME_DIR_FORMAT = "%H-%M-%S%z"


def ensure_workspace_dir_exists() -> Path:
    _WORKSPACE_DIRPATH.mkdir(exist_ok=True)
    read_or_create_file(_WORKSPACE_GITIGNORE_FILEPATH, _IGNORE_EVERYTHING_PATTERN)
    return _WORKSPACE_DIRPATH


def ensure_session_dir_exists(session_id: str, session_transcript_filepath: Path) -> Path:
    ensure_workspace_dir_exists()
    session_dirpath = _find_session_dirpath(session_id) or _session_dirpath(
        session_id, _ensure_session_start_published(session_id, session_transcript_filepath)
    )
    session_dirpath.mkdir(parents=True, exist_ok=True)
    return session_dirpath


def ensure_agent_dir_exists(
    session_id: str, session_transcript_filepath: Path, agent_type: str, agent_id: str
) -> Path:
    agent_dirpath = ensure_session_dir_exists(session_id, session_transcript_filepath) / agent_type / agent_id
    agent_dirpath.mkdir(parents=True, exist_ok=True)
    return agent_dirpath


def _find_session_dirpath(session_id: str) -> Path | None:
    return next(_WORKSPACE_DIRPATH.glob(f"*/*/{session_id}"), None)


def _ensure_session_start_published(session_id: str, session_transcript_filepath: Path) -> datetime:
    _TEMP_DIRPATH.mkdir(mode=0o700, exist_ok=True)
    session_started_at_filepath = _TEMP_DIRPATH / f"session-{session_id}-started-at.txt"
    if session_transcript_filepath.exists():
        session_started_at = transcript.session_started_at(session_transcript_filepath)
    else:
        session_started_at = datetime.now(UTC)
    # Concurrent callers compute different dates, hence different paths: the first one publishes
    # its date, the others read it back, and all return the same path
    return datetime.fromisoformat(read_or_create_file(session_started_at_filepath, session_started_at.isoformat()))


def _session_dirpath(session_id: str, session_started_at: datetime) -> Path:
    local_session_started_at = session_started_at.astimezone()
    return (
        _WORKSPACE_DIRPATH
        / local_session_started_at.strftime(_DATE_DIR_FORMAT)
        / local_session_started_at.strftime(_TIME_DIR_FORMAT)
        / session_id
    )
