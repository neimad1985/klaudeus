---
status: draft
---

# klaudeus

## Language

Write everything in this repository in English, code, messages, documentation and metadata included. Only [docs/TODO.md](docs/TODO.md) stays in French.

## Commands

Export a command in `[project.scripts]` only when users of the framework run it. A command that only serves development, packaging or checks, like the official hook events check, stays unexported: run it by `python -m`, as in [.pre-commit-config.yaml](.pre-commit-config.yaml).

## Releases

Pushing a tag publishes the package to PyPI. The tag also sets the package version, and every plugin carries that same version. Never write a version or create a tag by hand, release with [klaudeus-release](scripts/klaudeus-release), which takes the bare version number, without a `v` prefix:

```bash
scripts/klaudeus-release 0.2.0
```
