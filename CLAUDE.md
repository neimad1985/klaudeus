---
status: draft
---

# klaudeus

## Language

Write everything in this repository in English, code, messages, documentation and metadata included. Only [docs/TODO.md](docs/TODO.md) stays in French.

## Architecture

The framework is a prerequisite, that the user installs once with `uv tool install klaudeus`. A plugin holds no Python code and never installs anything: it plugs its hooks and skills into the installed framework. A plugin has no reliable moment to install: Claude Code has no event for installing, updating or reloading a plugin, the hooks of one event run in parallel, in no guaranteed order, and a plugin that only brings skills has no hook.

- One PyPI package, `klaudeus`, holds all the code: `klaudeus.core` for the shared code, `klaudeus.<feature>` for each feature, like `klaudeus.topics`. Code that looks generic goes in `klaudeus.core`
- One plugin per feature, `klaudeus-<feature>`, in [plugins/](plugins/), so that each feature is enabled and disabled alone, skills included: Claude Code only disables a skill with its plugin
- Keep strictly backward compatible everything an older plugin may call: commands, their options and output formats, hook modules, the arguments of the hook launcher, on-disk formats like `.klaudeus/`. Add, never remove, never change the meaning of an option
- Never fail silently: a missing or too old framework reaches the user through a `systemMessage`, with the command to run

## Commands

Export a command in `[project.scripts]` only when users of the framework run it. A command that only serves development, packaging or checks, like the official hook events check, stays unexported: run it by `python -m`, as in [.pre-commit-config.yaml](.pre-commit-config.yaml). Prefix a user command with its feature, like `klaudeus-topics-show`, so that no command shadows another.

## Code

- Let an improbable case crash, without handling it
- Name paths `*_dirpath` for a directory, `*_filepath` for a file, `*_filename` for a file name
- Use the harness vocabulary for its data, like `agent_id`, `agent_type`, `session_id`, never a homemade synonym
- Target Python 3.11, that vermin checks in pre-commit

## Branches

Work and commit on the `dev` branch, never on `main`. `main` is the default branch, the one a user clones when adding the marketplace: it only moves at a release, so that the plugins it serves always match the framework published on PyPI. A commit on `main` between 2 releases would ship plugins that call code the published framework lacks.

Keep the history linear: never create a merge commit, rebase instead. A GitHub ruleset requires a linear history on `main`, and rejects a release whose `dev` holds a merge commit.

## Releases

Pushing a tag publishes the package to PyPI. The tag also sets the package version, and every plugin carries that same version: its `plugin.json`, and the minimum framework version its hooks require. Never write a version or create a tag by hand, release with [klaudeus-release](scripts/klaudeus-release), from `dev` only. It takes the bare version number, without a `v` prefix, commits the release on `dev`, tags it, then pushes `dev`, `main` and the tag together, `main` moving forward to the release commit without force:

```bash
scripts/klaudeus-release 0.2.0
```

No workflow commits to the repository.

## Pitfalls

- `uv tool install` refuses a package that exposes no command
- `uvx` reuses the environment of an installed tool when its version fits, and silently creates another one otherwise: never launch a hook with `uvx`, it would hide a missing or too old framework
- prek refuses to run while `.pre-commit-config.yaml` has unstaged changes
- vermin only checks staged files: for the whole repository, run `prek run vermin --all-files`
- The `klaudeus-core` and `klaudeus-topics` repositories predate this architecture: never take them as a model
