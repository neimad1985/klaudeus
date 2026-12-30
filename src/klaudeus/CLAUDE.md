---
status: draft
---

# Hook code

- Put the hook of a feature in its `hook/` package, like [topics/hook/](topics/hook/), with its prompts in `hook/prompts/`. Keep `python -m klaudeus.<feature>` free for a future command line of the feature: a hook is not a command line
- Give each feature a single hook entry point, `hook/__main__.py`, that the launcher [klaudeus.core.run](core/run.py) runs, never a module per event. Its `main` passes to `dispatch_hook_event` a dictionary mapping each `HookEventName` to its function: a new event goes in `hooks.json` and in this dictionary. Pass `with_agent_dir=True` only when the feature needs the agent directory: its functions then receive it as 2nd argument, and an unrequested directory would litter the user's project with empty directories
- Name a hook function after what it ensures, like `ensure_topics_file_was_updated`
- Name a function that makes sure a directory exists `ensure_<thing>_exists`, like `ensure_agent_dir_exists`, and make it return the path it ensured
- Keep the imports of a hook light, no Typer and no heavy library: every event pays them at startup
- Write a dynamic value of a prompt as a marker named like a Python identifier, like `{{ topics_filepath }}`. Strip the final newline of a prompt file when reading it
