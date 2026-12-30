import json
import sys
from collections.abc import Callable, Mapping

from klaudeus.core.hook.event import HookEvent
from klaudeus.core.json import JsonObject
from klaudeus.core.workspace import ensure_agent_dir_exists

HookHandler = Callable[..., JsonObject | None]


def dispatch_hook_event(handlers: Mapping[str, HookHandler], *, with_agent_dir: bool = False) -> None:
    event = HookEvent.from_stdin()
    handler = handlers[event.name]
    if with_agent_dir:
        agent_dirpath = ensure_agent_dir_exists(
            event.session_id, event.session_transcript_filepath, event.agent_type, event.agent_id
        )
        output = handler(event, agent_dirpath)
    else:
        output = handler(event)
    if output:
        sys.stdout.write(json.dumps(output))
