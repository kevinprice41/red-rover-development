# Bug-fix shortcut command

## Requirements overview

The maintainer wants a bug-fix command that uses the same standards as the seven-step flow, in a modified form, and that runs through each step on its own all the way to the pull request without interruption.

The current flow stops at every command. Design waits for review. Both grills wait for interview answers. Planning stops before edits. The pull request waits for authorization. That remains the default for a new enhancement.

A bug fix restores intended behavior. When the bug report, current code, and tests already settle the decisions, the assistant can keep the artifacts and drop the pauses.

Grill of this design confirmed:

1. `/fix-bug` stops at the pull request. Merge stays a separate decision.
2. A bug fix still takes the next `.docs/tech-design/<sequence>/` number.
3. Self-grill auto-accepts a recommended answer only when that recommendation is grounded in the bug report, current code, or tests.
4. The seven interactive commands remain the default path.
5. The command is `/fix-bug`, with skill `red-rover-fix-bug`.
6. A bug fix still uses branch `tech-design/<sequence>`.
7. `/fix-bug` stops and hands off when the fix needs a product decision, data-model change, or cross-repo contract change.
8. The implementation plan stays in the `/fix-bug` run. There is no separate plan file.
9. Self-grill answers are stored at `.docs/tech-design/<sequence>/grill.md`.

## Current state

Baseline is `main` at `7c913fd`, after [`002`](../002/design.md). [`.docs/implementation/README.md`](../../implementation/README.md) still describes the earlier three-command install. The live command surface is the seven commands from `002`.

| Step | Cursor command | Skill | Pause today |
| --- | --- | --- | --- |
| 1. Design | `/start-technical-design` | `red-rover-design` | Stops after writing documentation with status `review` |
| 2. Grill design | `/grill-technical-design` | `red-rover-grill-design` | Waits for interview answers and confirmation |
| 3. Plan | `/plan-implementation` | `red-rover-plan` | Returns the plan and stops before editing files |
| 4. Implement | `/implement-from-design` | `red-rover-implement` | Stops after implementation |
| 5. Grill implementation | `/grill-implementation` | `red-rover-grill` | Waits for interview answers and confirmation |
| 6. Implementation docs | `/update-implementation-docs` | `red-rover-docs` | Separate command after grill |
| 7. Pull request | `/create-pull-request` | `red-rover-pr` | Separate command; creates the pull request when authorized |

[`scripts/links.py`](../../../scripts/links.py) requires the seven current skills and links every command file. Cursor install creates 8 links: the skill group plus seven commands. An all-host install creates 22 links. [`tests/test_install.py`](../../../tests/test_install.py) asserts those counts.

There is no bug-fix command, no shortcut standard, and no uninterrupted path from a bug report to a pull request.

## Target contract

Add one command and one skill. Keep the seven interactive commands as the default path. `/fix-bug` runs the seven steps in one command, writes the same artifacts, and continues until the pull request exists.

| Task | Cursor command | Codex | Claude Code | Skill |
| --- | --- | --- | --- | --- |
| Bug fix | `/fix-bug` | `$red-rover-fix-bug` | `/red-rover-fix-bug` | `red-rover-fix-bug` |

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

The bug report is the requirements artifact. It needs expected behavior, actual behavior, and reproduction. Links or knowledge from the user are enough.

## Modified step rules

`/fix-bug` still performs every standards step. The shortcut changes the pauses and the grill confirmation rule.

### 1. Design

Write `.docs/tech-design/<sequence>/` with the next sequence number and status `review`. The bug-fix design can be shorter than a feature design. It still contains:

- The bug report as the requirements artifact
- Current behavior and intended behavior
- Cause, fix, and files to change
- Diagrams for the failing flow and the fixed flow
- Tests that show the bug and the fix
- Lint and related checks

Do not skip the design documentation.

### 2. Grill the technical design

Run the same fact-finding grill against the requirements, current code, and current-state documentation. Do not wait for interview rounds. For each frontier question, record the recommended answer when that recommendation is grounded in the bug report, current code, or tests. Write those answers to `.docs/tech-design/<sequence>/grill.md`. Apply the recommended design revisions and mark the enhancement `accepted`.

If a question has no grounded recommendation, stop. Leave the design in `review` and name `grill-technical-design`.

### 3. Plan

Produce the implementation plan from the accepted design and keep it in the `/fix-bug` run. Do not write a separate plan file. Do not stop for a separate implement command.

### 4. Implement

Implement by following the design and the plan. Use branch `tech-design/<sequence>`. Create or enhance the tests named in the design. Run the lint and related checks named in the design.

### 5. Grill the implementation

Run the same fact-finding grill against the implementation, requirements, design, and tests. Record grounded recommended answers in `.docs/tech-design/<sequence>/grill.md`. Apply the recommended fixes. Do not wait for interview rounds.

If a question has no grounded recommendation, stop and name `grill-implementation`.

### 6. Implementation documentation

Update `.docs/implementation/` as the current state of the system.

### 7. Pull request

Create the pull request on `tech-design/<sequence>`. Invoking `/fix-bug` is authorization to create the pull request. The body contains what changed, the recorded grill results, a reference to the design docs, and a statement that the change used the bug-fix shortcut. Do not merge.

## Stop conditions

`/fix-bug` continues without interruption only while the change remains a bug fix. It stops and names the next interactive command when:

- The request adds behavior, rather than restoring intended behavior
- Expected behavior is unclear
- A grill question has no recommended answer grounded in the bug report, current code, or tests
- The fix needs a product decision, data-model change, or cross-repo contract change
- Tests cannot show the bug or the fix

When it stops, it leaves completed artifacts in place.

## Specifics

### New standard

Add [`standards/07-bug-fix-shortcut.md`](../../../standards/07-bug-fix-shortcut.md). Keep the seven-step order. State that `/fix-bug` is the modified uninterrupted path for a bug fix, and that the seven interactive commands remain the default.

Update [`standards/README.md`](../../../standards/README.md) to list the shortcut after the seven-step order.

### New command

`.cursor/commands/fix-bug.md`:

```markdown
# Fix bug

Run the Red Rover standards as a bug-fix shortcut, from the bug report through the pull request, without interruption.

Ask for the bug report as part of the initial interaction. It needs expected behavior, actual behavior, and reproduction. It could be links or knowledge from the user.

Follow the `red-rover-fix-bug` skill and its linked standards.

Use the next `.docs/tech-design/<sequence>/` number and branch `tech-design/<sequence>`.

Continue through design, design grill, plan, implementation, implementation grill, implementation documentation, and the pull request. Keep the plan in the run. Write self-grill answers to `.docs/tech-design/<sequence>/grill.md`. Stop only when a stop condition in the bug-fix shortcut standard is met. Do not merge.
```

### New skill

`.cursor/skills/red-rover-fix-bug/SKILL.md` contains the confirmed shortcut rules, the seven modified steps, the stop conditions, and a `references` symlink to `../../../standards`. The skill follows the new standard and the existing seven standards. It uses the existing step skills' artifact rules. It does not use their pause rules.

### Existing commands and skills

Leave the seven interactive commands and skills in place. They keep their current pauses. `/create-pull-request` still waits for authorization on the interactive path. `/fix-bug` treats the command invocation as authorization to create the pull request.

### Installer

Add `red-rover-fix-bug` to `REQUIRED` in [`scripts/links.py`](../../../scripts/links.py). Cursor setup creates 9 links: the skill group plus eight commands. An all-host install creates 25 links: 9 Cursor, 8 Codex, 8 Claude Code. After this change, rerun setup so the new command and skill appear.

### README and HOWTO

Add `/fix-bug` to the command tables. HOWTO keeps the seven-step interactive flow and adds a bug-fix shortcut section: when to use it, what it produces, and when it stops.

## New and enhanced

### New

- Command `fix-bug`
- Skill `red-rover-fix-bug`
- Standard 07 for the bug-fix shortcut
- Grill record at `.docs/tech-design/<sequence>/grill.md` for `/fix-bug` runs

### Enhanced

- Standards README, repository README, and HOWTO
- Installer `REQUIRED` set and install tests

### Unchanged

- The seven interactive commands and skills
- Sequence storage at `.docs/tech-design/<sequence>/`
- Branch name `tech-design/<sequence>`
- Pull-request body requirements, plus the shortcut statement
- Merge remains outside this enhancement
- Installer hosts, conflict handling, rollback, and retired-link cleanup

## Tests

Keep the current installer cases. Update counts and mappings:

1. Cursor default install creates the group link and eight command aliases. Each command file names its skill.
2. Codex and Claude Code installs expose the eight skill folders and resolvable standards references.
3. Repeated all-host setup creates 25 links. After Codex uninstall, 17 links remain.
4. Collision, rename, missing skill, missing reference, failed write, failed unlink, and bad flags keep the current assertions.
5. A missing `red-rover-fix-bug` skill blocks install.

No product-repository tests are required. This enhancement changes the shared workflow files, not a product runtime.

## Lint and related checks

- `python3 -m unittest discover -s tests -v`
- `bash -n scripts/setup.sh scripts/uninstall.sh`
- Confirm each of the eight skill `references` links resolves to `standards/`
- Confirm each of the eight command files names its skill
- Confirm standard 07 names `fix-bug` and `red-rover-fix-bug`

Do not add a language-specific linter. This repository is Markdown, Bash, and Python standard library.
