# Commands for each development step

## Requirements overview

The standards define the development order. The maintainer wants a command for each step, and wants grill of the technical design added after the design documentation exists and before planning.

The resulting order is:

1. Produce the technical design documentation.
2. Grill the technical design.
3. Plan implementation from that documentation.
4. Implement by following the design and the plan.
5. Grill the implementation.
6. Update implementation documentation.
7. Create the pull request.

Today only design, plan, and implementation grill have Cursor commands. Implement, implementation documentation, and the pull request are described in prose. `/grill-implementation` currently continues into implementation documentation and the pull request. Design review is required in prose and has no command.

Codex and Claude Code invoke skills, not Cursor commands. Each command therefore needs a matching skill so the three clients keep the same surface from [`001`](../001/design.md).

Out of scope for this enhancement: pull-request review and merge.

## Current state

Baseline is `main` at `1128b13`, after multi-client skills. [`.docs/implementation/README.md`](../../implementation/README.md) describes that install.

| Step | Standard | Cursor command | Skill |
| --- | --- | --- | --- |
| Produce technical design | [`01-design-documentation.md`](../../../standards/01-design-documentation.md) | `/start-technical-design` | `red-rover-design` |
| Grill technical design | none; [`01`](../../../standards/01-design-documentation.md) and [`HOWTO.md`](../../../HOWTO.md) say the user reviews the documentation | none | none |
| Plan implementation | [`02-follow-design-documentation.md`](../../../standards/02-follow-design-documentation.md) | `/plan-implementation` | `red-rover-plan` |
| Implement | [`02-follow-design-documentation.md`](../../../standards/02-follow-design-documentation.md) | none | none dedicated; `red-rover-plan` says plan or implement |
| Grill implementation | [`04-grill-implementation.md`](../../../standards/04-grill-implementation.md) | `/grill-implementation` | `red-rover-grill` |
| Update implementation documentation | [`05-implementation-documentation.md`](../../../standards/05-implementation-documentation.md) | none | `red-rover-plan` is named; no command |
| Create the pull request | [`03-consistent-pull-request.md`](../../../standards/03-consistent-pull-request.md) | none | none; grill and plan skills create the pull request |

[`scripts/links.py`](../../../scripts/links.py) requires the three current skills and links every `.cursor/commands/*.md` file. Cursor install creates 4 links: the skill group plus three commands. An all-host install creates 10 links. [`tests/test_install.py`](../../../tests/test_install.py) asserts those counts and the three command-to-skill mappings.

[`red-rover-plan`](../../../.cursor/skills/red-rover-plan/SKILL.md) stops after a plan when asked to plan. It also owns current-state documentation and pull-request close-out. [`red-rover-grill`](../../../.cursor/skills/red-rover-grill/SKILL.md) grills, fixes confirmed changes, then writes `.docs/implementation/` and can create the pull request. [`HOWTO.md`](../../../HOWTO.md) documents that combined close-out. Standard 01 says the design documentation is the artifact the user reviews, then names `plan-implementation` as the next command.

## Target contract

Give each step one Cursor command and one skill. Keep the three existing command names. Add four commands and four skills. Each command runs only its step, then names the next command.

| Step | Cursor command | Codex | Claude Code | Skill |
| --- | --- | --- | --- | --- |
| 1. Design | `/start-technical-design` | `$red-rover-design` | `/red-rover-design` | `red-rover-design` |
| 2. Grill design | `/grill-technical-design` | `$red-rover-grill-design` | `/red-rover-grill-design` | `red-rover-grill-design` |
| 3. Plan | `/plan-implementation` | `$red-rover-plan` | `/red-rover-plan` | `red-rover-plan` |
| 4. Implement | `/implement-from-design` | `$red-rover-implement` | `/red-rover-implement` | `red-rover-implement` |
| 5. Grill implementation | `/grill-implementation` | `$red-rover-grill` | `/red-rover-grill` | `red-rover-grill` |
| 6. Implementation docs | `/update-implementation-docs` | `$red-rover-docs` | `/red-rover-docs` | `red-rover-docs` |
| 7. Pull request | `/create-pull-request` | `$red-rover-pr` | `/red-rover-pr` | `red-rover-pr` |

```mermaid
flowchart TD
  design["1. start-technical-design"] --> grillDesign["2. grill-technical-design"]
  grillDesign --> plan["3. plan-implementation"]
  plan --> implement["4. implement-from-design"]
  implement --> grillImpl["5. grill-implementation"]
  grillImpl --> docs["6. update-implementation-docs"]
  docs --> pr["7. create-pull-request"]
```

```mermaid
flowchart LR
  commands[Seven Cursor commands] --> skills[Seven shared skills]
  codex[Codex skills] --> skills
  claude[Claude Code skills] --> skills
  skills --> standards[Six standards]
```

A later command refuses to run when its predecessor artifact is missing:

| Command | Required predecessor |
| --- | --- |
| `grill-technical-design` | `.docs/tech-design/<sequence>/` in `review`, and a matching history row |
| `plan-implementation` | that design documentation with status `accepted` |
| `implement-from-design` | accepted design documentation, plus an implementation plan from step 3 |
| `grill-implementation` | implementation that followed the design and the plan |
| `update-implementation-docs` | completed implementation grill and confirmed fixes |
| `create-pull-request` | implementation grill results and current `.docs/implementation/` |

`start-technical-design` still asks for requirements artifacts, writes `.docs/tech-design/<sequence>/` with status `review`, and stops. `plan-implementation` still returns a plan and stops before editing files.

## Step behavior

### 1. `start-technical-design` / `red-rover-design`

Produce the technical design documentation. After the documentation exists, name `grill-technical-design` as the next command. Do not plan or implement.

### 2. `grill-technical-design` / `red-rover-grill-design`

New. Grill the technical design against the requirements, current code, and current-state documentation. Use the same round-based interview as the implementation grill. Look up facts. Leave decisions to the user. After confirmation, revise the design documentation and mark the enhancement `accepted`. Name `plan-implementation` as the next command. Do not plan or implement.

### 3. `plan-implementation` / `red-rover-plan`

Plan only, and only after the design is `accepted`. Remove current-state documentation and pull-request close-out from this skill. After the plan exists, name `implement-from-design` as the next command. Do not implement.

### 4. `implement-from-design` / `red-rover-implement`

New. Implement by following the technical design and the plan. Use branch `tech-design/<sequence>`. Create or enhance tests when the design requires them. Run the lint and related checks named in the design. Do not grill, do not write `.docs/implementation/`, and do not create the pull request. After implementation, name `grill-implementation`.

### 5. `grill-implementation` / `red-rover-grill`

Keep the review and the round-based interview. After confirmation, fix the recommended changes. Stop there. Do not update `.docs/implementation/` and do not create the pull request. Name `update-implementation-docs` as the next command.

### 6. `update-implementation-docs` / `red-rover-docs`

New. Create or update `.docs/implementation/` as the current state of the system, using the same diagrams and flows as the design. Run only after implementation grill and confirmed fixes. Name `create-pull-request` as the next command.

### 7. `create-pull-request` / `red-rover-pr`

New. When authorized, create the pull request on branch `tech-design/<sequence>`. The body contains a logical description of what changed, the implementation grill results, and a reference to the design docs, including `sequence`, `date`, and `title`. This command creates the pull request. Review and merge stay outside this enhancement.

## Specifics

### New command files

`.cursor/commands/grill-technical-design.md`:

```markdown
# Grill technical design

Grill the technical design documentation against the requirements, current code, and current-state documentation.

Run this command only after `.docs/tech-design/<sequence>/` exists with status `review`.

Follow the `red-rover-grill-design` skill and its linked standards.

Once the grill is completed, recommend the changes. After confirmation, revise the design documentation and mark the enhancement `accepted`.

After the design is accepted, `plan-implementation` produces a plan that executes it.
```

`.cursor/commands/implement-from-design.md`:

```markdown
# Implement from design

Implement by following the technical design documentation and the implementation plan.

Run this command only after `.docs/tech-design/<sequence>/` exists with status `accepted`, the repository enhancement history records that sequence, and an implementation plan exists for that sequence.

Follow the `red-rover-implement` skill and its linked standards.

Use branch name `tech-design/<sequence>`. After implementation, `grill-implementation` reviews the change.
```

`.cursor/commands/update-implementation-docs.md`:

```markdown
# Update implementation docs

Create or update `.docs/implementation/` as the current state of the system.

Run this command only after implementation grill and confirmed fixes.

Follow the `red-rover-docs` skill and its linked standards.

After the documentation exists, `create-pull-request` opens the pull request.
```

`.cursor/commands/create-pull-request.md`:

```markdown
# Create pull request

Create a comprehensive pull request for the enhancement.

Run this command only after implementation grill and after `.docs/implementation/` represents the current state.

Follow the `red-rover-pr` skill and its linked standards.

Use branch name `tech-design/<sequence>`. The pull request contains a logical description of what changed, the results of the grill, and a reference to the design docs.
```

Existing commands keep their names. `start-technical-design.md` names `grill-technical-design` as the next command. `plan-implementation.md` requires an accepted design and names `implement-from-design`. `grill-implementation.md` stops after confirmed fixes and names `update-implementation-docs`.

### New skills

Each new skill folder contains `SKILL.md` and a `references` symlink to `../../../standards`, matching the current skills.

`red-rover-grill-design` follows the new grill-design standard. `red-rover-implement` follows standard 02. `red-rover-docs` follows standard 05. `red-rover-pr` follows standard 03.

`red-rover-design` produces documentation for review and names `grill-technical-design`. `red-rover-plan` becomes plan-only. `red-rover-grill` stays the implementation review. Neither plan nor implementation grill writes implementation documentation or creates the pull request.

### Standards

Add standard 06 for grill of the technical design. Keep the other five standards. Update the order to the seven steps. Name the command and skill on every step:

| Standard | Command | Skill |
| --- | --- | --- |
| 01 | `start-technical-design` | `red-rover-design` |
| 06 | `grill-technical-design` | `red-rover-grill-design` |
| 02 | `plan-implementation`, then `implement-from-design` | `red-rover-plan`, then `red-rover-implement` |
| 04 | `grill-implementation` | `red-rover-grill` |
| 05 | `update-implementation-docs` | `red-rover-docs` |
| 03 | `create-pull-request` | `red-rover-pr` |

Standard 01 currently names `plan-implementation` as the next command after the documentation exists. Point it at `grill-technical-design`, and require status `accepted` before planning. Standard 02 currently names only `plan-implementation`. Add the implement command and skill. Standard 05 currently names `red-rover-plan` and no command. Point it at `update-implementation-docs` and `red-rover-docs`. Standard 03 currently names no command. Point it at `create-pull-request` and `red-rover-pr`. Standard 04 keeps `grill-implementation` and stops after confirmed fixes. The close-out sentence stays: implementation grill first, then implementation docs, then the pull request. Those are now three commands.

### Installer

[`scripts/links.py`](../../../scripts/links.py) already links every command file and every `red-rover-*` skill folder. Expand `REQUIRED` so a missing new skill blocks install:

```python
REQUIRED = {
    "red-rover-design",
    "red-rover-grill-design",
    "red-rover-plan",
    "red-rover-implement",
    "red-rover-grill",
    "red-rover-docs",
    "red-rover-pr",
}
```

Keep the current link ownership, conflict, rollback, and retired-name behavior. Cursor setup creates 8 links: the skill group plus seven commands. An all-host install creates 22 links: 8 Cursor, 7 Codex, 7 Claude Code. Existing Cursor command links stay valid. After this change, rerun setup so the four new commands and skills appear.

### README and HOWTO

Replace the three-row command table with the seven-row table above. HOWTO uses the seven-step order, adds a section for each new command, and splits the current grill close-out so documentation and the pull request are their own steps. Existing Cursor users keep `/start-technical-design`, `/plan-implementation`, and `/grill-implementation`.

## New and enhanced

### New

- Commands `grill-technical-design`, `implement-from-design`, `update-implementation-docs`, and `create-pull-request`
- Skills `red-rover-grill-design`, `red-rover-implement`, `red-rover-docs`, and `red-rover-pr`
- Standard 06 for grill of the technical design
- Command and skill names on standards 02, 03, and 05

### Enhanced

- Standard 01 requires grill of the technical design before planning
- `plan-implementation` and `red-rover-plan` become plan-only and require an accepted design
- `grill-implementation` and `red-rover-grill` stop after confirmed fixes
- Standards, README, and HOWTO list seven commands in order
- Installer `REQUIRED` set and install tests cover seven skills and seven commands

### Unchanged

- Existing command names `start-technical-design`, `plan-implementation`, and `grill-implementation`
- Sequence storage at `.docs/tech-design/<sequence>/`
- Branch name `tech-design/<sequence>`
- Installer hosts, conflict handling, rollback, and retired-link cleanup
- Pull-request body requirements and the rule that the pull request follows implementation grill and implementation documentation

## Tests

Keep the current installer cases. Update counts and mappings:

1. Cursor default install creates the group link and seven command aliases. Each command file names its skill.
2. Codex and Claude Code installs expose the seven skill folders and resolvable standards references.
3. Repeated all-host setup creates 22 links. Selective uninstall still removes only the requested host.
4. Collision, rename, missing skill, missing reference, failed write, failed unlink, and bad flags keep the current assertions, using the new command and skill names where a fixture needs a real source file.
5. A missing `red-rover-grill-design`, `red-rover-implement`, `red-rover-docs`, or `red-rover-pr` skill blocks install.

No product-repository tests are required. This enhancement changes the shared workflow files, not a product runtime.

## Lint and related checks

- `python3 -m unittest discover -s tests -v`
- `bash -n scripts/setup.sh scripts/uninstall.sh`
- Confirm each of the seven skill `references` links resolves to `standards/`
- Confirm each of the seven command files names its skill
- Confirm standards 01 through 06 name the command for every step they own

Do not add a language-specific linter. This repository is Markdown, Bash, and Python standard library.
