import hashlib
import os
import tempfile
from pathlib import Path


def read_or_create_file(filepath: Path, creation_text: str) -> str:
    # Written aside, then published by a hard link that fails if the file exists: unlike
    # `open("x")`, a concurrent reader never sees a partial content
    descriptor, candidate_filename = tempfile.mkstemp(dir=filepath.parent, prefix=f".{filepath.name}.")
    candidate_filepath = Path(candidate_filename)
    with os.fdopen(descriptor, "w", encoding="utf-8") as candidate:
        candidate.write(creation_text)
    try:
        os.link(candidate_filepath, filepath)
        read_text = creation_text
    except FileExistsError:
        read_text = filepath.read_text(encoding="utf-8")
    finally:
        candidate_filepath.unlink()
    return read_text


def save_file_state(filepath: Path) -> None:
    _digest_filepath(filepath).write_text(_digest(filepath), encoding="utf-8")


def file_state_exists(filepath: Path) -> bool:
    return _digest_filepath(filepath).exists()


def file_has_changed(filepath: Path) -> bool:
    return _digest_filepath(filepath).read_text(encoding="utf-8") != _digest(filepath)


def _digest_filepath(filepath: Path) -> Path:
    return filepath.with_name(f".{filepath.name}.sha256")


def _digest(filepath: Path) -> str:
    return hashlib.sha256(filepath.read_bytes()).hexdigest()
