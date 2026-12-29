import json
import sys
from collections.abc import Callable, Mapping

from klaudeus.core.hook.event import HookEvent
from klaudeus.core.json import JsonObject

HookHandler = Callable[[HookEvent], JsonObject | None]


def dispatch_hook_event(handlers: Mapping[str, HookHandler]) -> None:
    event = HookEvent.from_stdin()
    output = handlers[event.name](event)
    if output:
        sys.stdout.write(json.dumps(output))
