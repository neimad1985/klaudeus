from klaudeus.core.hook.event import HookEvent
from klaudeus.core.json import JsonObject


def additional_context(event: HookEvent, text: str) -> JsonObject:
    return {
        "hookSpecificOutput": {
            "hookEventName": event.name,
            "additionalContext": _wrap_in_hook_tag(event.name, text),
        }
    }


def block(event: HookEvent, reason: str) -> JsonObject:
    return {"decision": "block", "reason": _wrap_in_hook_tag(event.name, reason)}


def _wrap_in_hook_tag(event_name: str, text: str) -> str:
    return f'<hook event="{event_name}">\n{text}\n</hook>'
