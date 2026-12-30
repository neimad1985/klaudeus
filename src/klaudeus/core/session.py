import getpass
import tempfile
from datetime import UTC, datetime
from pathlib import Path

from klaudeus.core.transcript.read import first_timestamp
from klaudeus.core.files import read_or_create_file

_TEMP_DIRPATH = Path(tempfile.gettempdir()) / f"klaudeus-{getpass.getuser()}"


def session_started_at(session_id: str, session_transcript_filepath: Path) -> datetime:
    cache_filepath = _TEMP_DIRPATH / f"session-{session_id}-started-at.txt"
    if cache_filepath.exists():
        return datetime.fromisoformat(cache_filepath.read_text(encoding="utf-8"))
    _TEMP_DIRPATH.mkdir(mode=0o700, exist_ok=True)
    if session_transcript_filepath.exists():
        started_at = first_timestamp(session_transcript_filepath)
    else:
        started_at = datetime.now(UTC)
    # Concurrent callers compute different dates: the first one publishes its date, the others
    # read it back, and all return the same date
    return datetime.fromisoformat(read_or_create_file(cache_filepath, started_at.isoformat()))
