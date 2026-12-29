import hashlib
import os
import tempfile
from pathlib import Path


def ensure_file_exists(filepath: Path) -> None:
    filepath.parent.mkdir(parents=True, exist_ok=True)
    try:
        filepath.open("x", encoding="utf-8").close()
    except FileExistsError:
        pass


def create_file_if_absent(filepath: Path, text: str) -> bool:
    # Written aside, then published by a hard link that fails if the file exists: unlike
    # `open("x")`, a concurrent reader never sees a partial content
    descriptor, candidate_filename = tempfile.mkstemp(dir=filepath.parent, prefix=f".{filepath.name}.")
    candidate_filepath = Path(candidate_filename)
    with os.fdopen(descriptor, "w", encoding="utf-8") as candidate:
        candidate.write(text)
    try:
        os.link(candidate_filepath, filepath)
        return True
    except FileExistsError:
        return False
    finally:
        candidate_filepath.unlink()


def save_file_digest(filepath: Path) -> None:
    _digest_filepath(filepath).write_text(_digest(filepath), encoding="utf-8")


def file_has_changed(filepath: Path) -> bool:
    return _digest_filepath(filepath).read_text(encoding="utf-8") != _digest(filepath)


def _digest_filepath(filepath: Path) -> Path:
    return filepath.with_name(f".{filepath.name}.sha256")


def _digest(filepath: Path) -> str:
    return hashlib.sha256(filepath.read_bytes()).hexdigest()
