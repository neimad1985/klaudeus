from pathlib import Path

from klaudeus.core.workspace.session import ensure_session_dir_exists


def ensure_agent_dir_exists(session_id: str, session_transcript_filepath: Path, agent_type: str, agent_id: str) -> Path:
    agent_dirpath = ensure_session_dir_exists(session_id, session_transcript_filepath) / agent_type / agent_id
    agent_dirpath.mkdir(parents=True, exist_ok=True)
    return agent_dirpath
