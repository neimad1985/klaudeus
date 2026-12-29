from pathlib import Path

from klaudeus.core.workspace.session import ensure_workspace_ignored, session_dirpath


def agent_dirpath(session_id: str, session_transcript_filepath: Path, agent_type: str, agent_id: str) -> Path:
    return session_dirpath(session_id, session_transcript_filepath) / agent_type / agent_id


def ensure_agent_dir(agent_dirpath: Path) -> None:
    agent_dirpath.mkdir(parents=True, exist_ok=True)
    ensure_workspace_ignored()
