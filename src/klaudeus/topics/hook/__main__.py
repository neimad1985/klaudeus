from pathlib import Path

from klaudeus.core.files import ensure_file_exists, file_has_changed, save_file_digest
from klaudeus.core.hook.event import HookEvent, HookEventName
from klaudeus.core.hook.handler import dispatch_hook_event
from klaudeus.core.hook.output import additional_context, block
from klaudeus.core.json import JsonObject
from klaudeus.core.workspace.agent import ensure_agent_dir

_TOPICS_FILENAME = "topics.md"
_PROMPTS_DIRPATH = Path(__file__).resolve().parent / "prompts"
_PROTOCOL_INSTRUCTION_PROMPT = "protocol_instruction.md"
_PROTOCOL_VIOLATION_PROMPT = "protocol_violation.md"
_TOPICS_FILEPATH_PLACEHOLDER = "{{ topics_filepath }}"


def ensure_topics_file_exists_and_instruct_agent(event: HookEvent) -> JsonObject:
    topics_filepath = _topics_filepath(event)
    ensure_file_exists(topics_filepath)
    save_file_digest(topics_filepath)
    return additional_context(event, _prompt(_PROTOCOL_INSTRUCTION_PROMPT, topics_filepath))


def ensure_topics_file_was_updated(event: HookEvent) -> JsonObject | None:
    topics_filepath = _topics_filepath(event)
    if event.stop_hook_active or file_has_changed(topics_filepath):
        save_file_digest(topics_filepath)
        return None
    return block(event, _prompt(_PROTOCOL_VIOLATION_PROMPT, topics_filepath))


def _topics_filepath(event: HookEvent) -> Path:
    agent_dirpath = ensure_agent_dir(
        event.session_id, event.session_transcript_filepath, event.agent_type, event.agent_id
    )
    return agent_dirpath / _TOPICS_FILENAME


def _prompt(prompt_filename: str, topics_filepath: Path) -> str:
    text = (_PROMPTS_DIRPATH / prompt_filename).read_text(encoding="utf-8").rstrip("\n")
    return text.replace(_TOPICS_FILEPATH_PLACEHOLDER, str(topics_filepath))


def main() -> None:
    dispatch_hook_event(
        {
            HookEventName.SESSION_START: ensure_topics_file_exists_and_instruct_agent,
            HookEventName.SUBAGENT_START: ensure_topics_file_exists_and_instruct_agent,
            HookEventName.STOP: ensure_topics_file_was_updated,
            HookEventName.SUBAGENT_STOP: ensure_topics_file_was_updated,
        }
    )


if __name__ == "__main__":
    main()
