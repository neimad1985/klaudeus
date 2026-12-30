import os
from datetime import datetime
from pathlib import Path

from klaudeus.core.files import read_or_create_file

_WORKSPACE_DIRNAME = ".klaudeus"
_WORKSPACE_GITIGNORE_FILENAME = ".gitignore"
_IGNORE_EVERYTHING_PATTERN = "*\n"
_DATE_DIR_FORMAT = "%Y-%m-%d"
_TIME_DIR_FORMAT = "%H-%M-%S%z"


def ensure_agent_dir_exists(session_id: str, session_started_at: datetime, agent_type: str, agent_id: str) -> Path:
    workspace_dirpath = _ensure_workspace_dir_exists()
    session_dirpath = _ensure_session_dir_exists(workspace_dirpath, session_id, session_started_at)
    agent_type_dirpath = session_dirpath / agent_type
    agent_type_dirpath.mkdir(exist_ok=True)
    agent_dirpath = agent_type_dirpath / agent_id
    agent_dirpath.mkdir(exist_ok=True)
    return agent_dirpath


def _ensure_workspace_dir_exists() -> Path:
    workspace_dirpath = _workspace_dirpath()
    workspace_dirpath.mkdir(exist_ok=True)
    read_or_create_file(workspace_dirpath / _WORKSPACE_GITIGNORE_FILENAME, _IGNORE_EVERYTHING_PATTERN)
    return workspace_dirpath


def _ensure_session_dir_exists(workspace_dirpath: Path, session_id: str, session_started_at: datetime) -> Path:
    session_dirpath = _find_session_dirpath(workspace_dirpath, session_id) or _session_dirpath(
        workspace_dirpath, session_id, session_started_at
    )
    session_dirpath.mkdir(parents=True, exist_ok=True)
    return session_dirpath


def _workspace_dirpath() -> Path:
    return Path(os.environ["CLAUDE_PROJECT_DIR"]) / _WORKSPACE_DIRNAME


def _find_session_dirpath(workspace_dirpath: Path, session_id: str) -> Path | None:
    return next(workspace_dirpath.glob(f"*/*/{session_id}"), None)


def _session_dirpath(workspace_dirpath: Path, session_id: str, session_started_at: datetime) -> Path:
    local_session_started_at = session_started_at.astimezone()
    return (
        workspace_dirpath
        / local_session_started_at.strftime(_DATE_DIR_FORMAT)
        / local_session_started_at.strftime(_TIME_DIR_FORMAT)
        / session_id
    )
