from pathlib import Path

from klaudeus.core.files import ensure_file_exists, file_has_changed, save_file_digest

_TOPICS_FILENAME = "topics.md"


def topics_filepath(agent_dirpath: Path) -> Path:
    return agent_dirpath / _TOPICS_FILENAME


def ensure_topics_file_exists(agent_dirpath: Path) -> Path:
    filepath = topics_filepath(agent_dirpath)
    ensure_file_exists(filepath, "")
    return filepath


def save_topics_file_digest(filepath: Path) -> None:
    save_file_digest(filepath)


def topics_file_was_updated_since_last_check(filepath: Path) -> bool:
    updated = file_has_changed(filepath)
    save_file_digest(filepath)
    return updated
