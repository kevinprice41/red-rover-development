# Red Rover development

Design, plan, implement, and review Red Rover changes with Cursor, Codex or Claude Code. The three clients use the same [standards](standards/README.md) and [skill files](.cursor/skills/).

Produce the technical design documentation first. Grill that design before planning. Then plan implementation from the accepted documentation. The plan executes the design. It does not replace it.

The seven interactive commands are the default path. `/fix-bug` is the uninterrupted shortcut for a bug fix.

Record each logical enhancement in repository sequence at `.docs/tech-design/<sequence>/`, with date, title, and status, so application changes stay ordered over time.

## Install

From a permanent checkout on macOS or Linux, with Bash and Python 3.9+ available as `python3`, select a client. Omit `--host` for the original Cursor setup.

```bash
./scripts/setup.sh --host codex
./scripts/setup.sh --host claude
./scripts/setup.sh --host cursor
```

For all three clients, use the following commands to install, check or remove this checkout’s links.

```bash
./scripts/setup.sh --host all
./scripts/setup.sh --host all --check
./scripts/uninstall.sh --host all
```

## Use in a product repository

| Task | Cursor command | Codex skill | Claude Code skill |
| --- | --- | --- | --- |
| [Design](.cursor/skills/red-rover-design/SKILL.md) | `/start-technical-design` | `$red-rover-design` | `/red-rover-design` |
| [Grill design](.cursor/skills/red-rover-grill-design/SKILL.md) | `/grill-technical-design` | `$red-rover-grill-design` | `/red-rover-grill-design` |
| [Plan](.cursor/skills/red-rover-plan/SKILL.md) | `/plan-implementation` | `$red-rover-plan` | `/red-rover-plan` |
| [Implement](.cursor/skills/red-rover-implement/SKILL.md) | `/implement-from-design` | `$red-rover-implement` | `/red-rover-implement` |
| [Grill implementation](.cursor/skills/red-rover-grill/SKILL.md) | `/grill-implementation` | `$red-rover-grill` | `/red-rover-grill` |
| [Implementation docs](.cursor/skills/red-rover-docs/SKILL.md) | `/update-implementation-docs` | `$red-rover-docs` | `/red-rover-docs` |
| [Pull request](.cursor/skills/red-rover-pr/SKILL.md) | `/create-pull-request` | `$red-rover-pr` | `/red-rover-pr` |
| [Bug fix](.cursor/skills/red-rover-fix-bug/SKILL.md) | `/fix-bug` | `$red-rover-fix-bug` | `/red-rover-fix-bug` |

See the [walkthrough and troubleshooting guide](HOWTO.md) and [installer behavior and tests](.docs/implementation/README.md).
