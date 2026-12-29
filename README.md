---
status: draft
---

# klaudeus

klaudeus extends Claude Code: a Python framework, and plugins that use it, one per feature.

## Plugins

- `klaudeus-topics`: makes every Claude Code agent keep a topics file, the tree of everything its session opens

## Install

The framework requires [uv](https://docs.astral.sh/uv/).

1. Install the framework, once:

   ```sh
   uv tool install klaudeus
   ```

2. In Claude Code, add the marketplace:

   ```text
   /plugin marketplace add neimad1985/klaudeus
   ```

3. Install each plugin you want, like:

   ```text
   /plugin install klaudeus-topics@klaudeus
   ```

4. Reload the plugins of every open session:

   ```text
   /reload-plugins
   ```

When the framework is missing, a plugin hook says so in Claude Code, with the command to run.

## Update

1. Update your plugins, like:

   ```sh
   claude plugin update klaudeus-topics@klaudeus
   ```

2. Update the framework:

   ```sh
   uv tool upgrade klaudeus
   ```

3. Reload the plugins of every open session:

   ```text
   /reload-plugins
   ```

A session that is not reloaded keeps its old hooks. A plugin newer than the framework says so at its first hook, with the command to run.

## Uninstall

Disabling or uninstalling a plugin stops its hooks and skills. The framework stays installed, with its commands, until you remove it:

```sh
uv tool uninstall klaudeus
```
