# Red Rover development

Design, plan and review Red Rover changes with Cursor, Codex or Claude Code. The three clients use the same [standards](standards/README.md) and [skill files](.cursor/skills/).

Produce the technical design documentation first. Then plan implementation from that documentation. The plan executes the design. It does not replace it.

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
| [Plan](.cursor/skills/red-rover-plan/SKILL.md) | `/plan-implementation` | `$red-rover-plan` | `/red-rover-plan` |
| [Review](.cursor/skills/red-rover-grill/SKILL.md) | `/grill-implementation` | `$red-rover-grill` | `/red-rover-grill` |

See the [walkthrough and troubleshooting guide](HOWTO.md) and [installer behavior and tests](.docs/implementation/README.md).
