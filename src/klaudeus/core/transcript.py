import json
from datetime import datetime
from itertools import islice
from pathlib import Path

_SESSION_START_MAX_LINES = 100


def session_started_at(session_transcript_filepath: Path) -> datetime:
    with session_transcript_filepath.open(encoding="utf-8") as transcript:
        # Timestamp expected near the start, at no fixed line: the search tolerates a bound,
        # and fails beyond it, signaling a change of the transcript format
        for line in islice(transcript, _SESSION_START_MAX_LINES):
            timestamp = json.loads(line).get("timestamp") if line.strip() else None
            if timestamp:
                return datetime.fromisoformat(timestamp)
    raise ValueError(
        f"no timestamp in the first {_SESSION_START_MAX_LINES} lines of {session_transcript_filepath}"
    )
