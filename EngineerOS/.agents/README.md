# Optional explorer agents

These independently authored examples demonstrate a reusable pattern:
an instruction file defines evidence, permissions and stop conditions;
a narrow command-line helper performs deterministic read-only operations.

- [Documentation explorer](documentation-explorer.md): list, search and read bundled Markdown.
- [Database explorer](database-explorer.md): list and describe synthetic SQLite objects.

An assistant should read the relevant instruction file when the human explicitly
requests the explorer. These are instruction-based roles, not automatically
registered autonomous agents. No external services or model API are required.
Use the [local development setup](../.dev/README.md) if desired.
