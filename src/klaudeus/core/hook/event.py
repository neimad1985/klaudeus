import json
import sys
from enum import StrEnum
from pathlib import Path
from typing import Self

from klaudeus.core.json import JsonObject

_MAIN_AGENT = "main"


class HookEventName(StrEnum):
    CONFIG_CHANGE = "ConfigChange"
    CWD_CHANGED = "CwdChanged"
    DIRECTORY_ADDED = "DirectoryAdded"
    ELICITATION = "Elicitation"
    ELICITATION_RESULT = "ElicitationResult"
    FILE_CHANGED = "FileChanged"
    INSTRUCTIONS_LOADED = "InstructionsLoaded"
    INTERRUPT = "Interrupt"
    MESSAGE_DISPLAY = "MessageDisplay"
    NOTIFICATION = "Notification"
    PERMISSION_DENIED = "PermissionDenied"
    PERMISSION_REQUEST = "PermissionRequest"
    POST_COMPACT = "PostCompact"
    POST_MODEL_SWITCH = "PostModelSwitch"
    POST_TOOL_BATCH = "PostToolBatch"
    POST_TOOL_USE = "PostToolUse"
    POST_TOOL_USE_FAILURE = "PostToolUseFailure"
    PRE_COMPACT = "PreCompact"
    PRE_MODEL_SWITCH = "PreModelSwitch"
    PRE_SKILL_SHELL_COMMAND = "PreSkillShellCommand"
    PRE_TOOL_USE = "PreToolUse"
    SESSION_END = "SessionEnd"
    SESSION_START = "SessionStart"
    SETUP = "Setup"
    STOP = "Stop"
    STOP_FAILURE = "StopFailure"
    SUBAGENT_START = "SubagentStart"
    SUBAGENT_STOP = "SubagentStop"
    TASK_COMPLETED = "TaskCompleted"
    TASK_CREATED = "TaskCreated"
    TEAMMATE_IDLE = "TeammateIdle"
    USER_PROMPT_EXPANSION = "UserPromptExpansion"
    USER_PROMPT_SUBMIT = "UserPromptSubmit"
    WORKTREE_CREATE = "WorktreeCreate"
    WORKTREE_REMOVE = "WorktreeRemove"


class HookEvent:
    def __init__(self, payload: JsonObject) -> None:
        self._payload = payload

    @classmethod
    def from_stdin(cls) -> Self:
        return cls(json.loads(sys.stdin.buffer.read()))

    @property
    def name(self) -> str:
        return HookEventName(self._payload["hook_event_name"]).value

    @property
    def session_id(self) -> str:
        return self._payload["session_id"]

    @property
    def agent_id(self) -> str:
        return self._payload.get("agent_id", _MAIN_AGENT)

    @property
    def agent_type(self) -> str:
        return self._payload.get("agent_type", _MAIN_AGENT)

    @property
    def session_transcript_filepath(self) -> Path:
        # Session transcript, which is also the main agent's: the `transcript_path` field
        # designates it on every event, subagent events included, whose own transcript is
        # `agent_transcript_path`
        return Path(self._payload["transcript_path"])

    @property
    def agent_transcript_filepath(self) -> Path:
        return Path(self._payload.get("agent_transcript_path", self._payload["transcript_path"]))

    @property
    def stop_hook_active(self) -> bool:
        return self._payload["stop_hook_active"]
