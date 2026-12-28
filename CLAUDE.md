---
status: draft
---

# klaudeus

## Language

Write everything in this repository in English, code, messages, documentation and metadata included.

## Metapackage

This package ships no code. Never add files under a `klaudeus/` directory: a `klaudeus/__init__.py` would break the `klaudeus` namespace package that the suite packages, like `klaudeus-core`, share. When a new package joins the suite, add it to `dependencies` in [pyproject.toml](pyproject.toml), with a `>=` lower bound, then release.

## Releases

Pushing a tag publishes the package to PyPI. The tag also sets the package version, so name it with the bare version number, without a `v` prefix. Always create an annotated tag, never a lightweight one:

```bash
git tag --annotate 0.1.0 --message "0.1.0"
git push origin 0.1.0
```
