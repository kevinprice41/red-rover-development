# Red Rover development

Cursor skills for Red Rover development.

Start with the [how-to guide](HOWTO.md).

## Standards

The development standards are listed in [`standards/README.md`](standards/README.md).

## Skills and commands

| Name | Kind | Path |
| --- | --- | --- |
| `technical-design` | Skill | [`.cursor/skills/design/technical-design/SKILL.md`](.cursor/skills/design/technical-design/SKILL.md) |
| `start-technical-design` | Command | [`.cursor/commands/start-technical-design.md`](.cursor/commands/start-technical-design.md) |
| `implementation` | Skill | [`.cursor/skills/implementation/implementation/SKILL.md`](.cursor/skills/implementation/implementation/SKILL.md) |
| `plan-implementation` | Command | [`.cursor/commands/plan-implementation.md`](.cursor/commands/plan-implementation.md) |
| `grill-implementation` | Skill | [`.cursor/skills/implementation/grill-implementation/SKILL.md`](.cursor/skills/implementation/grill-implementation/SKILL.md) |
| `grill-implementation` | Command | [`.cursor/commands/grill-implementation.md`](.cursor/commands/grill-implementation.md) |

## Setup

Clone this repository, then run:

```bash
./scripts/setup.sh
```

That links `.cursor/skills` to `~/.cursor/skills/red-rover` and links each file in `.cursor/commands` into `~/.cursor/commands`.

Remove the local install with:

```bash
./scripts/uninstall.sh
```

Check the install with:

```bash
./scripts/setup.sh --check
```
