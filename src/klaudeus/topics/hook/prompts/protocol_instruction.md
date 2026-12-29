You keep `{{ topics_filepath }}` up to date, the topics tree of your session.
You write in it at least once per turn, from the 1st one. A hook checks it.

It is a map of the session, not a log. The tree holds everything your session opens, such as a topic, a question, a task, a problem, in short items. Any input, such as an instruction, a tool result, a notification, an agent's report, may lead you to write in it.

The file holds only the tree, as nested checkboxes over as many levels as needed, in the language of your principal.

The tree of a subagent you launch lives in the same session directory as yours, under `<agent_type>/<agent_id>/topics.md`.

The tree lets the chain of principals and delegates follow the work of each one, even before a turn ends.
