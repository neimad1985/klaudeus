---
status: draft
---

# Plugins

- Put in a plugin only `.claude-plugin/plugin.json`, `hooks/hooks.json` and `skills/`. No Python code, and no `bin/` directory, that claude.ai and Cowork refuse
- List each plugin in [marketplace.json](../.claude-plugin/marketplace.json), by its relative path
- `claude --plugin-dir` takes the plugin root, the one holding `.claude-plugin/plugin.json`, never the repository root

## Hooks

Give every hook of every plugin the same command. It asks uv where the framework lives, tells the user if it is missing, then hands over to the shared launcher, which checks the installed version against the one the plugin requires:

```sh
python="$(uv tool dir)/klaudeus/bin/python"; [ -x "$python" ] || { printf '%s' '{"systemMessage": "klaudeus-<feature>: uv or the klaudeus framework is missing. Run: uv tool install klaudeus"}'; exit 0; }; exec "$python" -m klaudeus.core.run klaudeus.<feature>.hook --requires <version>
```

Repeat the command under each event of `hooks.json`: no syntax groups several events.

## Skills

- Name a framework command bare, as in a terminal
- Tell the agent what to do when the command is not found: warn the user that the framework is missing, with `uv tool install klaudeus`

## Paths

A plugin does not know where Claude Code installs it. Never hard-code a path to a Claude Code directory, and never reach the directory of another plugin.

- `${CLAUDE_PLUGIN_ROOT}`: the plugin install directory, which changes with each version. Use it for a file of the plugin, in a hook command or in a skill text
- `${CLAUDE_PLUGIN_DATA}`: the plugin data directory, which survives updates. Use it for a state of the plugin
- These 2 variables do not exist in the commands that agents run: a framework command never relies on them
- `CLAUDE_PROJECT_DIR`: the project of the session, given to hooks
- `CLAUDE_ENV_FILE`: a file where a session start hook writes `export` lines, that the next agent commands receive. Use it to give agents a variable or a `PATH` directory that only a hook knows
