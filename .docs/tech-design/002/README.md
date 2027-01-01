# 002 Commands for each development step

| Field | Value |
| --- | --- |
| sequence | `002` |
| date | 2027-01-01 |
| title | Commands for each development step |
| supersedes | none |
| baseline | [`main`](../../../README.md) at `1128b13`, after [`001`](../001/README.md); current install and command surface in [`.docs/implementation/`](../../implementation/README.md) |
| repository | `red-rover-development` |
| status | implemented |

Repository history: [`../README.md`](../README.md).

## Requirements artifacts

- Maintainer request, 2027-01-01: review `red-rover-development` and make sure each development step has a command, in the standards order
- Maintainer clarification, 2027-01-01: keep the standards sequence; the gap is that not every step has a command
- Maintainer command, 2027-01-01: run `start-technical-design` to implement that change
- Maintainer decision, 2027-01-01: add grill of the technical design after the design documentation exists and before planning
- Maintainer acceptance, 2027-01-01: accept the design with grill design included, then implement
- [Standards order](../../../standards/README.md) before this enhancement: produce technical design, plan implementation, implement, grill implementation, update implementation documentation, create the pull request
- Current commands: [`start-technical-design`](../../../.cursor/commands/start-technical-design.md), [`plan-implementation`](../../../.cursor/commands/plan-implementation.md), [`grill-implementation`](../../../.cursor/commands/grill-implementation.md)
- Current skills: [`red-rover-design`](../../../.cursor/skills/red-rover-design/SKILL.md), [`red-rover-plan`](../../../.cursor/skills/red-rover-plan/SKILL.md), [`red-rover-grill`](../../../.cursor/skills/red-rover-grill/SKILL.md)
- Prior enhancement [`001` Multi-client skills](../001/design.md)

## Documents

| Document | Contents |
| --- | --- |
| [design.md](design.md) | Command and skill map for the seven steps, grill design, close-out split, installer and tests, lint |

This enhancement stays in `red-rover-development`. Product repositories keep their own technical design sequences. This design adds a command and skill for each step that currently has none, including grill of the technical design, and it keeps the existing three command names.
