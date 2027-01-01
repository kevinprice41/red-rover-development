# Portable Red Rover skills

- design-id: multi-client-skills
- version: v1
- Requirements from the maintainer request are to support Codex and Claude Code alongside Cursor, report failed writes, prevent partial installs and clean up retired commands. Preserve the [design](../../../../standards/01-design-documentation.md), [planning](../../../../standards/02-follow-design-documentation.md) and [review](../../../../standards/04-grill-implementation.md) workflows.

## Distribution

Keep one set of namespaced skill folders. Each contains a real SKILL.md and a relative references link to the standards. Keep the Cursor source path so its existing group link survives a pull. Cursor commands delegate by skill name. Link individual folders for the other clients. For example, a personal Codex link named red-rover-plan points to the checkout’s .cursor/skills/red-rover-plan directory.

```mermaid
flowchart LR
  commands[Cursor commands] --> group[Cursor group link]
  group --> source[Shared skill directories]
  codex[Codex personal skills] --> source
  claude[Claude Code personal skills] --> source
  source --> standards[Repository standards]
```

## Installer

Retain the shell entry points. Use Python's standard library for filesystem exceptions and one plan across all requested clients. Default to Cursor. A link belongs to this checkout only if its destination and literal target match the install layout. Detect retired command names from the links themselves, even if their targets no longer exist.

```mermaid
flowchart TD
  scan[Inspect selected destinations] --> mode{Operation}
  mode -->|check| report[Report drift without writing]
  mode -->|install| preflight{Sources valid and no conflicts?}
  preflight -->|no| stop[Fail before writes]
  preflight -->|yes| apply[Create missing links then retire stale links]
  mode -->|uninstall| remove[Remove only matching links]
  apply -->|error| rollback[Reverse completed operations and report errors]
  remove -->|error| rollback
```

Test real temporary home directories, repeated runs, legacy Cursor links, renamed commands, conflicts and injected I/O failures. Check references from installed paths. Keep automatic PR creation subject to the user's authorization. No application data changes.
