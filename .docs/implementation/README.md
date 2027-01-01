# Current state

[Design 003](../tech-design/003/design.md) · [Enhancement history](../tech-design/README.md) · [HOWTO](../../HOWTO.md) · [Standards](../../standards/README.md) · [Installer](../../scripts/links.py)

`red-rover-development` holds the shared Red Rover development standards, Cursor commands, skills, and local installer. Product repositories keep their own `.docs/tech-design/` sequences and `.docs/implementation/` current-state docs. Commands run in the repository being designed or implemented.

The seven interactive commands are the default path. `/fix-bug` is the uninterrupted shortcut for a bug fix. Merge stays outside both paths.

## Logical breakdown

| Part | Path | Role |
| --- | --- | --- |
| Standards | [`standards/`](../../standards/) | Source of truth for the seven steps and the bug-fix shortcut |
| Skills | [`.cursor/skills/`](../../.cursor/skills/) | Shared skill files the three clients load |
| Commands | [`.cursor/commands/`](../../.cursor/commands/) | Cursor entry points that name a skill |
| Installer | [`scripts/links.py`](../../scripts/links.py) | Creates, checks, and removes user links for this checkout |
| Enhancement history | [`.docs/tech-design/`](../tech-design/README.md) | Sequence of designs for this repository |
| Current state | `.docs/implementation/` | This documentation |

Each skill folder contains `SKILL.md` and a `references` symlink to `../../../standards`. The standards are the source of truth. Skills and commands tell each assistant how to follow those standards.

## How clients load the workflow

```mermaid
flowchart LR
  cursor[Cursor aliases] --> skills[Eight shared SKILL.md files]
  codex[Codex user links] --> skills
  claude[Claude Code user links] --> skills
  skills --> standards[Seven standards]
```

Cursor setup links `.cursor/skills` to `~/.cursor/skills/red-rover` and each command file into `~/.cursor/commands/`. Codex links each skill folder into `~/.agents/skills/`. Claude Code links each skill folder into `~/.claude/skills/`.

| Task | Cursor command | Codex | Claude Code | Skill |
| --- | --- | --- | --- | --- |
| Design | `/start-technical-design` | `$red-rover-design` | `/red-rover-design` | [`red-rover-design`](../../.cursor/skills/red-rover-design/SKILL.md) |
| Grill design | `/grill-technical-design` | `$red-rover-grill-design` | `/red-rover-grill-design` | [`red-rover-grill-design`](../../.cursor/skills/red-rover-grill-design/SKILL.md) |
| Plan | `/plan-implementation` | `$red-rover-plan` | `/red-rover-plan` | [`red-rover-plan`](../../.cursor/skills/red-rover-plan/SKILL.md) |
| Implement | `/implement-from-design` | `$red-rover-implement` | `/red-rover-implement` | [`red-rover-implement`](../../.cursor/skills/red-rover-implement/SKILL.md) |
| Grill implementation | `/grill-implementation` | `$red-rover-grill` | `/red-rover-grill` | [`red-rover-grill`](../../.cursor/skills/red-rover-grill/SKILL.md) |
| Implementation docs | `/update-implementation-docs` | `$red-rover-docs` | `/red-rover-docs` | [`red-rover-docs`](../../.cursor/skills/red-rover-docs/SKILL.md) |
| Pull request | `/create-pull-request` | `$red-rover-pr` | `/red-rover-pr` | [`red-rover-pr`](../../.cursor/skills/red-rover-pr/SKILL.md) |
| Bug fix | `/fix-bug` | `$red-rover-fix-bug` | `/red-rover-fix-bug` | [`red-rover-fix-bug`](../../.cursor/skills/red-rover-fix-bug/SKILL.md) |

## Interactive flow

```mermaid
flowchart TD
  design["1. start-technical-design"] --> grillDesign["2. grill-technical-design"]
  grillDesign --> plan["3. plan-implementation"]
  plan --> implement["4. implement-from-design"]
  implement --> grillImpl["5. grill-implementation"]
  grillImpl --> docs["6. update-implementation-docs"]
  docs --> pr["7. create-pull-request"]
```

Each interactive command runs only its step, then names the next command.

| Command | Required predecessor | Stops after |
| --- | --- | --- |
| `start-technical-design` | Requirements artifacts from the user | Design docs in `.docs/tech-design/<sequence>/` with status `review` |
| `grill-technical-design` | That design in `review`, and a matching history row | Confirmed design revisions and status `accepted` |
| `plan-implementation` | Accepted design documentation | The plan, before editing files |
| `implement-from-design` | Accepted design and an implementation plan | Implementation on `tech-design/<sequence>` |
| `grill-implementation` | Implementation that followed the design and the plan | Confirmed fixes |
| `update-implementation-docs` | Completed implementation grill and confirmed fixes | Current-state docs in `.docs/implementation/` |
| `create-pull-request` | Implementation grill results and current `.docs/implementation/` | The pull request, when authorized |

Both grills interview in rounds. Each round asks every question that can be asked now, numbers each question, and gives a recommended answer. `yes` accepts the recommendation. The assistant looks up facts. Decisions stay with the user. The assistant does not act until the user confirms a shared understanding.

`/create-pull-request` waits for authorization on the interactive path. The pull request contains what changed, the implementation grill results, and a reference to the design docs, including `sequence`, `date`, and `title`.

## Bug-fix shortcut

```mermaid
flowchart TD
  start["/fix-bug with bug report"] --> gate{Bug fix with grounded decisions?}
  gate -->|no| stop[Stop and name the next interactive command]
  gate -->|yes| design["1. Write .docs/tech-design/sequence/ status review"]
  design --> grillDesign["2. Self-grill design, write grill.md, mark accepted"]
  grillDesign --> plan["3. Keep the implementation plan in the run"]
  plan --> implement["4. Implement on tech-design/sequence"]
  implement --> grillImpl["5. Self-grill implementation, update grill.md, apply recommended fixes"]
  grillImpl --> docs["6. Update .docs/implementation/"]
  docs --> pr["7. Create the pull request"]
```

```mermaid
flowchart LR
  interactive[Seven interactive commands] --> skills[Existing step skills]
  fix["/fix-bug"] --> shortcut[red-rover-fix-bug]
  shortcut --> skills
  shortcut --> standards[Standards plus bug-fix shortcut standard]
  skills --> standards
```

`/fix-bug` still produces the standards artifacts. It writes the next `.docs/tech-design/<sequence>/`, including the enhancement `README.md` and `.docs/tech-design/README.md`. It self-grills the design, keeps the plan in the run, implements on `tech-design/<sequence>`, self-grills the implementation, updates `.docs/implementation/`, and creates the pull request. Self-grill answers are stored in `.docs/tech-design/<sequence>/grill.md`. Invoking `/fix-bug` authorizes creating the pull request. It does not merge.

Self-grill auto-accepts a recommended answer only when that recommendation is grounded in the bug report, current code, or tests. `/fix-bug` stops and names the next interactive command when the request is not a bug fix, expected behavior is unclear, a grill question has no grounded recommendation, the fix needs a product decision, data-model change, or cross-repo contract change, or tests cannot show the bug or the fix. When it stops, it leaves completed artifacts in place.

## Artifacts

Each repository records logical enhancements in sequence:

```text
.docs/tech-design/
  README.md
  001/
    README.md
    design.md
```

- `sequence` is a zero-padded integer: `001`, `002`, `003`. It is the lasting identity of the enhancement.
- Each enhancement records `sequence`, `date`, `title`, `baseline`, `status`, `supersedes` when it replaces an earlier enhancement, and references to the requirements artifacts.
- Status is `review`, `accepted`, `implemented`, or `superseded`.
- A published enhancement is not overwritten. A later change takes the next sequence number.
- One branch maps to one enhancement: `tech-design/<sequence>`.
- `.docs/implementation/` is the current state of the system. Design documentation is iterative. Implementation documentation is the end current state.

## Installer

The two Bash entry points run the same Python module. Cursor keeps a group link and eight command aliases. Codex and Claude Code each get eight directory links. Skill files live under `.cursor/skills/` so existing Cursor installations pick up updates in place. Each skill’s `references` link resolves to this checkout’s standards.

[`scripts/links.py`](../../scripts/links.py) requires the eight current skills and links every command file. Cursor install creates 9 links: the skill group plus eight commands. An all-host install creates 25 links: 9 Cursor, 8 Codex, 8 Claude Code.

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

`--host` accepts `cursor`, `codex`, `claude`, or `all`. Setup, `--check`, and uninstall use the same selector. After a command or skill is added, rerun setup so the new links appear.

## Verify

Run `python3 -m unittest discover -s tests -v`. The [tests](../../tests/test_install.py) use temporary homes and copies of the checkout. They exercise aliases, skill references, host selection, repeated operations, upgrade cleanup, conflicts, read-only checks and failed writes.

Current installer assertions:

1. Cursor default install creates the group link and eight command aliases. Each command file names its skill.
2. Codex and Claude Code installs expose the eight skill folders and resolvable standards references.
3. Repeated all-host setup creates 25 links. After Codex uninstall, 17 links remain.
4. Collision, rename, missing skill, missing reference, failed write, failed unlink, and bad flags keep the current assertions.
5. A missing `red-rover-fix-bug` skill blocks install.

Related checks: `bash -n scripts/setup.sh scripts/uninstall.sh`, confirm each of the eight skill `references` links resolves to `standards/`, and confirm each of the eight command files names its skill.

For a manual check, start the selected client in a different repository after installing. Use the planning invocation in the [command table](../../HOWTO.md#commands-and-skills) with a known design sequence. Verify the client loads the linked standards and returns a plan without editing the product repository.
