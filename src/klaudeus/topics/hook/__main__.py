import sys
from importlib.resources import files
from pathlib import Path

from klaudeus.core.files import file_has_changed, file_state_exists, save_file_state
from klaudeus.core.hook.event import HookEvent, HookEventName
from klaudeus.core.hook.handler import dispatch_hook_event
from klaudeus.core.hook.output import additional_context, block
from klaudeus.core.json import JsonObject

_TOPICS_FILENAME = "topics.md"
_PROMPTS_DIRPATH = files(__package__) / "prompts"
_TOPICS_FILE_INSTRUCTION_PROMPT = "topics_file_instruction.md"
_TOPICS_FILE_NOT_UPDATED_PROMPT = "topics_file_not_updated.md"
_TOPICS_FILEPATH_PLACEHOLDER = "{{ topics_filepath }}"


def assign_topics_file_to_agent(event: HookEvent, agent_dirpath: Path) -> JsonObject:
    topics_filepath = _topics_filepath(agent_dirpath)
    topics_filepath.touch()
    save_file_state(topics_filepath)
    return additional_context(event, _prompt(_TOPICS_FILE_INSTRUCTION_PROMPT, topics_filepath))


def ensure_topics_file_was_updated(event: HookEvent, agent_dirpath: Path) -> JsonObject | None:
    topics_filepath = _topics_filepath(agent_dirpath)
    if not topics_filepath.exists():
        sys.stderr.write(
            f"klaudeus-topics: no topics file assigned to {event.agent_type}/{event.agent_id} before {event.name},"
            " assigned now: plugin loaded during the session, start hook not run, or file deleted\n"
        )
        topics_filepath.touch()
        save_file_state(topics_filepath)
        return block(event, _prompt(_TOPICS_FILE_INSTRUCTION_PROMPT, topics_filepath))
    if not file_state_exists(topics_filepath):
        sys.stderr.write(f"klaudeus-topics: no saved state for {topics_filepath}, saved now\n")
    elif not event.stop_hook_active and not file_has_changed(topics_filepath):
        return block(event, _prompt(_TOPICS_FILE_NOT_UPDATED_PROMPT, topics_filepath))
    save_file_state(topics_filepath)
    return None


def _topics_filepath(topics_dirpath: Path) -> Path:
    return topics_dirpath / _TOPICS_FILENAME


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
        },
        needs_agent_dir=True,
    )


if __name__ == "__main__":
    main()
