# Multi-client skills

## Requirements overview

Red Rover development currently installs Cursor skills and commands from one checkout. The same design, plan, and grill workflows need to run in Codex and Claude Code without copying the standards.

The installer must keep Cursor as the default, add the other clients by host selector, refuse collisions before writing, roll back a failed write, and retire links that this checkout no longer owns.

## Current state

[`scripts/setup.sh`](../../../scripts/setup.sh) links `.cursor/skills` to `~/.cursor/skills/red-rover` and links each command file into `~/.cursor/commands`. There is no Codex or Claude Code install path. A failed write can leave a partial install. Retired command names stay behind.

Skill folders are `technical-design`, `implementation`, and `grill-implementation`. Standards links are relative to those nested folders, so another client cannot load the same skill directory unchanged.

## Target contract

Keep one set of namespaced skill folders. Each contains a real `SKILL.md` and a relative `references` link to the standards. Keep the Cursor source path so its existing group link survives a pull. Cursor commands delegate by skill name. Link individual folders for the other clients.

| Skill | Cursor command | Codex | Claude Code |
| --- | --- | --- | --- |
| `red-rover-design` | `/start-technical-design` | `$red-rover-design` | `/red-rover-design` |
| `red-rover-plan` | `/plan-implementation` | `$red-rover-plan` | `/red-rover-plan` |
| `red-rover-grill` | `/grill-implementation` | `$red-rover-grill` | `/red-rover-grill` |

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

`--host` accepts `cursor`, `codex`, `claude`, or `all`. Setup, `--check`, and uninstall use the same selector.

## New and enhanced

### New

- Codex and Claude Code skill links
- Shared `red-rover-*` skill folders
- Python installer with preflight, rollback, and retired-link cleanup
- Installer tests against temporary homes

### Enhanced

- Cursor setup, check, and uninstall
- Skill and command names used by the three clients
- README and HOWTO install and invocation tables

### Unchanged

- The five standards as the source of truth
- Cursor command names
- Sequence storage at `.docs/tech-design/<sequence>/`

## Tests

1. Cursor default install creates the group link and three command aliases.
2. Codex and Claude Code installs expose the three skill folders and resolvable standards references.
3. Repeated setup and selective uninstall leave only the requested hosts.
4. A collision fails before any write and leaves foreign files untouched.
5. Renamed or deleted commands retire matching links and leave foreign links alone.
6. A missing skill or missing standards reference blocks install.
7. A failed write or failed unlink rolls back completed link changes.
8. Unknown flags do not install.

## Lint and related checks

- `python3 -m unittest discover -s tests -v`
- `bash -n scripts/setup.sh scripts/uninstall.sh`
- Confirm each skill `references` link resolves to `standards/`
