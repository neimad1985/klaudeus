import json
from datetime import datetime
from itertools import islice
from pathlib import Path

_FIRST_TIMESTAMP_MAX_LINES = 100


def first_timestamp(transcript_filepath: Path) -> datetime:
    with transcript_filepath.open(encoding="utf-8") as transcript:
        # Timestamp expected near the start, at no fixed line: the search tolerates a bound,
        # and fails beyond it, signaling a change of the transcript format
        for line in islice(transcript, _FIRST_TIMESTAMP_MAX_LINES):
            timestamp = json.loads(line).get("timestamp") if line.strip() else None
            if timestamp:
                return datetime.fromisoformat(timestamp)
    raise ValueError(f"no timestamp in the first {_FIRST_TIMESTAMP_MAX_LINES} lines of {transcript_filepath}")
