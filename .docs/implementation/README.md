# Skill installation

[Design v1](../tech-design/multi-client-skills/v1/README.md) · [Client commands and paths](../../HOWTO.md) · [Installer](../../scripts/links.py)

The two Bash entry points run the same Python module. Cursor keeps a group link and three command aliases. Codex and Claude Code each get three directory links. Skill files live under `.cursor/skills/` so existing Cursor installations pick up updates in place. Each skill’s `references` link resolves to this checkout’s standards.

```mermaid
flowchart LR
  cursor[Cursor aliases] --> skills[Three shared SKILL.md files]
  codex[Codex user links] --> skills
  claude[Claude Code user links] --> skills
  skills --> standards[Five standards]
```

## How links change

```mermaid
flowchart TD
  plan[Inspect selected paths] --> check[Check reports drift]
  plan --> install[Setup refuses conflicts before writing]
  plan --> uninstall[Uninstall preserves foreign paths]
  install --> create[Add missing links]
  create --> retire[Remove retired links]
  uninstall --> retire
  retire --> done[Report result]
  create -->|failure| undo[Reverse completed link changes]
  retire -->|failure| undo
```

A matching link must point literally to the expected absolute path in this checkout. For removed commands and skills, the installer reconstructs that path from the destination name. This also works for broken links. No manifest or persistent state file is required.

Setup returns a failure for collisions. Uninstall removes matching links but reports collisions and exits nonzero. A write error triggers best-effort rollback. Newly created empty directories can remain. Run one installer at a time. The scripts do not recover automatically from a process kill or a second filesystem error during rollback.

## Verify

Run `python3 -m unittest discover -s tests -v`. The [tests](../../tests/test_install.py) use temporary homes and copies of the checkout. They exercise aliases, skill references, host selection, repeated operations, upgrade cleanup, conflicts, read-only checks and failed writes.

For a manual check, start the selected client in a different repository after installing. Use the planning invocation in the [command table](../../HOWTO.md#commands-and-skills) with a known design version. Verify the client loads the linked standards and returns a plan without editing the product repository.
