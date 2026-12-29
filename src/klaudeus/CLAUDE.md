---
status: draft
---

# Hook code

- Give each feature a single hook entry point, its `__main__.py`, that the launcher [klaudeus.core.run](core/run.py) runs, never a module per event. It passes to `dispatch_hook_event` a dictionary mapping each `HookEventName` to its function: a new event goes in `hooks.json` and in this dictionary
- Keep the imports of a hook light, no Typer and no heavy library: every event pays them at startup
- Write a dynamic value of a prompt as a marker named like a Python identifier, like `{{ topics_filepath }}`. Strip the final newline of a prompt file when reading it
