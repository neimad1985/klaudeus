import sys
from pathlib import Path

from klaudeus.core.hook.event import HookEvent, HookEventName
from klaudeus.core.hook.handler import dispatch_hook_event
from klaudeus.core.hook.output import additional_context, block
from klaudeus.core.json import JsonObject
from klaudeus.core.workspace import ensure_agent_dir_exists
from klaudeus.topics.topics_file import (
    ensure_topics_file_exists,
    save_topics_file_state,
    topics_file_was_updated_since_last_check,
    topics_filepath,
)

_PROMPTS_DIRPATH = Path(__file__).resolve().parent / "prompts"
_TOPICS_FILE_INSTRUCTION_PROMPT = "topics_file_instruction.md"
_TOPICS_FILE_NOT_UPDATED_PROMPT = "topics_file_not_updated.md"
_TOPICS_FILEPATH_PLACEHOLDER = "{{ topics_filepath }}"


def assign_topics_file_to_agent(event: HookEvent) -> JsonObject:
    topics_dirpath = _ensure_agent_dir_exists(event)
    filepath = ensure_topics_file_exists(topics_dirpath)
    save_topics_file_state(topics_dirpath)
    return additional_context(event, _prompt(_TOPICS_FILE_INSTRUCTION_PROMPT, filepath))


def ensure_topics_file_was_updated(event: HookEvent) -> JsonObject | None:
    topics_dirpath = _ensure_agent_dir_exists(event)
    filepath = topics_filepath(topics_dirpath)
    if not filepath.exists():
        sys.stderr.write(
            f"klaudeus-topics: no topics file assigned to {event.agent_type}/{event.agent_id} before {event.name},"
            " assigned now: plugin loaded during the session, or start hook not run\n"
        )
        ensure_topics_file_exists(topics_dirpath)
        save_topics_file_state(topics_dirpath)
        return block(event, _prompt(_TOPICS_FILE_INSTRUCTION_PROMPT, filepath))
    if topics_file_was_updated_since_last_check(topics_dirpath) or event.stop_hook_active:
        return None
    return block(event, _prompt(_TOPICS_FILE_NOT_UPDATED_PROMPT, filepath))


def _ensure_agent_dir_exists(event: HookEvent) -> Path:
    return ensure_agent_dir_exists(event.session_id, event.session_transcript_filepath, event.agent_type, event.agent_id)


def _prompt(prompt_filename: str, topics_filepath: Path) -> str:
    text = (_PROMPTS_DIRPATH / prompt_filename).read_text(encoding="utf-8").rstrip("\n")
    return text.replace(_TOPICS_FILEPATH_PLACEHOLDER, str(topics_filepath))


def main() -> None:
    dispatch_hook_event(
        {
            HookEventName.SESSION_START: assign_topics_file_to_agent,
            HookEventName.SUBAGENT_START: assign_topics_file_to_agent,
            HookEventName.STOP: ensure_topics_file_was_updated,
            HookEventName.SUBAGENT_STOP: ensure_topics_file_was_updated,
        }
    )


if __name__ == "__main__":
    main()
