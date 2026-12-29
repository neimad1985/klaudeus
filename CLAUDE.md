---
status: draft
---

# klaudeus

## Language

Write everything in this repository in English, code, messages, documentation and metadata included. Only [docs/TODO.md](docs/TODO.md) stays in French.

## Releases

Pushing a tag publishes the package to PyPI. The tag also sets the package version, and every plugin carries that same version. Never write a version or create a tag by hand, release with [klaudeus-release](scripts/klaudeus-release), which takes the bare version number, without a `v` prefix:

```bash
scripts/klaudeus-release 0.2.0
```
