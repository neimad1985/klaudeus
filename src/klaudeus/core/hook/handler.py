import json
import sys
from collections.abc import Callable, Mapping

from klaudeus.core.hook.event import HookEvent
from klaudeus.core.json import JsonObject
from klaudeus.core.session import session_started_at
from klaudeus.core.workspace import ensure_agent_dir_exists

HookHandler = Callable[..., JsonObject | None]


def dispatch_hook_event(handlers: Mapping[str, HookHandler], *, needs_agent_dir: bool = False) -> None:
    event = HookEvent.from_stdin()
    handler = handlers[event.name]
    if needs_agent_dir:
        started_at = session_started_at(event.session_id, event.session_transcript_filepath)
        agent_dirpath = ensure_agent_dir_exists(event.session_id, started_at, event.agent_type, event.agent_id)
        output = handler(event, agent_dirpath)
    else:
        output = handler(event)
    if output:
        sys.stdout.write(json.dumps(output))
