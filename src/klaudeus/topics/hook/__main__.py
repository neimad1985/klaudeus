import sys
from pathlib import Path

from klaudeus.core.files import file_has_changed, save_file_state
from klaudeus.core.hook.event import HookEvent, HookEventName
from klaudeus.core.hook.handler import dispatch_hook_event
from klaudeus.core.hook.output import additional_context, block
from klaudeus.core.json import JsonObject
from klaudeus.core.workspace import ensure_agent_dir_exists

_TOPICS_FILENAME = "topics.md"
_PROMPTS_DIRPATH = Path(__file__).resolve().parent / "prompts"
_TOPICS_FILE_INSTRUCTION_PROMPT = "topics_file_instruction.md"
_TOPICS_FILE_NOT_UPDATED_PROMPT = "topics_file_not_updated.md"
_TOPICS_FILEPATH_PLACEHOLDER = "{{ topics_filepath }}"


def assign_topics_file_to_agent(event: HookEvent) -> JsonObject:
    topics_filepath = _ensure_agent_dir_exists(event) / _TOPICS_FILENAME
    topics_filepath.touch()
    save_file_state(topics_filepath)
    return additional_context(event, _prompt(_TOPICS_FILE_INSTRUCTION_PROMPT, topics_filepath))


def ensure_topics_file_was_updated(event: HookEvent) -> JsonObject | None:
    topics_filepath = _ensure_agent_dir_exists(event) / _TOPICS_FILENAME
    if not topics_filepath.exists():
        sys.stderr.write(
            f"klaudeus-topics: no topics file assigned to {event.agent_type}/{event.agent_id} before {event.name},"
            " assigned now: plugin loaded during the session, or start hook not run\n"
        )
        topics_filepath.touch()
        save_file_state(topics_filepath)
        return block(event, _prompt(_TOPICS_FILE_INSTRUCTION_PROMPT, topics_filepath))
    if event.stop_hook_active or file_has_changed(topics_filepath):
        save_file_state(topics_filepath)
        return None
    return block(event, _prompt(_TOPICS_FILE_NOT_UPDATED_PROMPT, topics_filepath))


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
