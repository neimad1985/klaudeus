from pathlib import Path

from klaudeus.core.files import ensure_file_exists, file_has_changed, save_file_state

_TOPICS_FILENAME = "topics.md"


def topics_filepath(topics_dirpath: Path) -> Path:
    return topics_dirpath / _TOPICS_FILENAME


def ensure_topics_file_exists(topics_dirpath: Path) -> Path:
    filepath = topics_filepath(topics_dirpath)
    ensure_file_exists(filepath, "")
    return filepath


def save_topics_file_state(topics_dirpath: Path) -> None:
    save_file_state(topics_filepath(topics_dirpath))


def topics_file_was_updated_since_last_check(topics_dirpath: Path) -> bool:
    filepath = topics_filepath(topics_dirpath)
    updated = file_has_changed(filepath)
    save_file_state(filepath)
    return updated
