from klaudeus.core.hook.event import HookEventName
from klaudeus.core.hook.handler import dispatch_hook_event
from klaudeus.topics.protocol import enforce_topics_protocol, setup_topics_protocol

dispatch_hook_event(
    {
        HookEventName.SESSION_START: setup_topics_protocol,
        HookEventName.SUBAGENT_START: setup_topics_protocol,
        HookEventName.STOP: enforce_topics_protocol,
        HookEventName.SUBAGENT_STOP: enforce_topics_protocol,
    }
)
