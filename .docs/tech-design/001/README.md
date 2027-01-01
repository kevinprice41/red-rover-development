# 001 Multi-client skills

| Field | Value |
| --- | --- |
| sequence | `001` |
| date | 2027-01-01 |
| title | Multi-client skills |
| supersedes | none |
| baseline | Cursor-only install from `scripts/setup.sh`, with skills under `.cursor/skills/design` and `.cursor/skills/implementation` |
| repository | `red-rover-development` |
| status | implemented |

Repository history: [`../README.md`](../README.md).

## Requirements artifacts

- Maintainer request: support Codex and Claude Code alongside Cursor
- Keep Cursor as the default install
- Report failed writes, prevent partial installs, and clean up retired commands
- Preserve the design, planning, and review workflows in the five standards

## Documents

| Document | Contents |
| --- | --- |
| [design.md](design.md) | Shared skill layout, installer contract, tests, lint |

This repository owns the shared skills, Cursor commands, and local installer. Product repositories keep their own technical design sequences.
