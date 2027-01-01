# 003 Bug-fix shortcut command

| Field | Value |
| --- | --- |
| sequence | `003` |
| date | 2027-01-01 |
| title | Bug-fix shortcut command |
| supersedes | none |
| baseline | [`main`](../../../README.md) at `7c913fd`, after [`002`](../002/README.md); current install and command surface in [`.docs/implementation/`](../../implementation/README.md) |
| repository | `red-rover-development` |
| status | implemented |

Repository history: [`../README.md`](../README.md).

## Requirements artifacts

- Maintainer request, 2027-01-01: think through a bug-fix command that is a shortcut through the standards, produces a modified version, and runs through each step on its own all the way to the pull request without interruption
- Maintainer command, 2027-01-01: run `start-technical-design` for this enhancement
- Grill confirmation, 2027-01-01: stop at the pull request, keep sequence numbering and `tech-design/<sequence>`, auto-accept only grounded grill recommendations, keep the seven interactive commands as the default, use `/fix-bug`, stop on wider changes, keep the plan in the run, and store grill answers at `.docs/tech-design/<sequence>/grill.md`
- [Standards order](../../../standards/README.md): produce technical design, grill the technical design, plan implementation, implement, grill the implementation, update implementation documentation, create the pull request
- Current commands and skills from [`002`](../002/design.md)
- Prior enhancements [`001`](../001/design.md) and [`002`](../002/design.md)

## Documents

| Document | Contents |
| --- | --- |
| [design.md](design.md) | Bug-fix shortcut contract, modified grill and close-out rules, command and skill, installer and tests, lint |

This enhancement stays in `red-rover-development`. Product repositories keep their own technical design sequences. The seven interactive commands remain the default path. This design adds `/fix-bug` as the uninterrupted shortcut for a bug fix.
