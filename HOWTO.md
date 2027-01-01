# How to use Red Rover development

This repository holds the shared skills, Cursor commands, and standards for Red Rover development. Use it to design, grill the design, plan, implement, grill the implementation, document, and open a pull request in a consistent way. `/fix-bug` is the uninterrupted shortcut for a bug fix.

The standards are the source of truth. The skills and commands tell each assistant how to follow those standards.

## 1. Install

Run the installer from a checkout you intend to keep. It uses Bash, Python 3.9+ and symbolic links. No Python packages or client credentials are required.

Use the same host selector for setup, verification and removal. Choose `cursor` (the default), `codex`, `claude` or `all`. For example, to add Codex while keeping Cursor installed, run:

```bash
./scripts/setup.sh --host codex
./scripts/setup.sh --host codex --check
```

To remove just those links, run `./scripts/uninstall.sh --host codex`.

| Target | Personal location |
| --- | --- |
| [Cursor](https://cursor.com/docs/context/skills) | `~/.cursor/skills/red-rover` and individual aliases under `~/.cursor/commands/` |
| [Codex](https://developers.openai.com/codex/skills/) | `~/.agents/skills/red-rover-*` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `~/.claude/skills/red-rover-*` |

These paths are visible across projects. Some clients also read other clients’ skill directories. Host selection controls where the installer writes links. It does not isolate the clients.

### Upgrades and troubleshooting

- Existing Cursor users can keep `/start-technical-design`, `/plan-implementation`, and `/grill-implementation`. Direct skill invocations use the names in the table below. Rerun setup for the installed hosts after pulling, especially when a command or skill changes name.
- Run `./scripts/setup.sh --host all --check` if you installed all three. The check reports missing, conflicting and retired links without writing. Use the specific host if you only installed one.
- Resolve conflicts by inspecting the reported path. If another checkout owns it, uninstall from that checkout first. Keep unrelated files. Uninstall before moving or deleting a checkout.
- Restart the client or reload Cursor if discovery is stale. The check validates files and links. It cannot confirm that a client has loaded them.

## 2. What is in this repository

| Path | Purpose |
| --- | --- |
| [`standards/`](standards/) | The seven development standards |
| [`.cursor/skills/`](.cursor/skills/) | Shared skills each assistant follows during design, grill, plan, implementation, documentation, and pull request |
| [`.cursor/commands/`](.cursor/commands/) | Commands that start those workflows |
| [`scripts/setup.sh`](scripts/setup.sh) | Local install |
| [`scripts/uninstall.sh`](scripts/uninstall.sh) | Local uninstall |

### Standards

1. [Design documentation must exist](standards/01-design-documentation.md)
2. [Development should be done by following the design documentation](standards/02-follow-design-documentation.md)
3. [Implementation should create a consistent pull request](standards/03-consistent-pull-request.md)
4. [Grill implementation to make sure it aligns with the design](standards/04-grill-implementation.md)
5. [Implementation documentation should exist to represent the current state of the repository](standards/05-implementation-documentation.md)
6. [Grill the technical design before planning](standards/06-grill-design.md)
7. [Bug-fix shortcut](standards/07-bug-fix-shortcut.md)

### Commands and skills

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

The examples below use Cursor commands. Substitute the corresponding Codex or Claude Code invocation from the table.

## 3. Development flow

Use this order:

1. Produce the technical design documentation.
2. Grill the technical design.
3. Plan the implementation from that documentation.
4. Implement by following the design and the plan.
5. Grill the implementation.
6. After confirmation, fix recommended changes.
7. Update implementation documentation.
8. Create the pull request.

The first product of technical design is the documentation in `.docs/tech-design/<sequence>/`, recorded in the repository enhancement history with status `review`. Grill that documentation before planning implementation. Planning starts after the enhancement is `accepted`.

The implementation plan executes the technical design documentation. A plan, outline, or conversation is not the design.

Design documentation is iterative. Implementation documentation is the current state of the system.

Do implementation grill first, then implementation docs, and then the pull request.

The seven interactive commands are the default path. For a bug fix, `/fix-bug` runs those steps on its own through the pull request. See [Bug-fix shortcut](#12-bug-fix-shortcut).

## 4. Start a technical design

In the repository being designed, run:

```text
/start-technical-design
```

The assistant will walk the design process with you, then write the technical design documentation.

### Provide requirements

The location of requirements artifacts is not known in advance. At the start of the technical design, provide them as links or as knowledge.

The assistant will also review the existing implementation source code and implementation documents before producing the design.

### What the technical design must contain

- A reference to the requirements artifacts that drove the design
- An overview of the requirements
- Detailed and comprehensive diagrams for each flow and solution
- Specifics and code examples for what is required to change
- A list of what is new and what is enhanced
- If data models change, an entity diagram and details of the change
- References to code, prior documents, and artifacts needed for the implementation
- If applicable, creating or enhancing tests
- Appropriate linting and related checks for the code, without overkill
- Recommendations based on coding standards

The standard does not name a required language.

### Where the design is stored

```text
.docs/tech-design/
  README.md
  001/
    README.md
    design.md
  002/
```

- `sequence` is a zero-padded integer: `001`, `002`, `003`. It is the lasting identity of the enhancement and the order of application changes in the repository.
- A published enhancement is not overwritten. A later change takes the next sequence number.
- Each enhancement records `sequence`, `date`, `title`, `baseline`, `status`, `supersedes` when it replaces an earlier enhancement, and references to the requirements artifacts.
- Date is recorded. Date does not replace sequence as the order key.
- Title is the human name of the change. Title is not the folder identity.
- `.docs/tech-design/README.md` is the repository enhancement history.

Example:

```text
.docs/tech-design/README.md
.docs/tech-design/001/
.docs/tech-design/002/
```

## 5. Grill the technical design

After the technical design documentation exists with status `review`, run:

```text
/grill-technical-design
```

This is a design review to ensure the technical design meets the requirements and fits the current solution.

The grill uses the same rounds as the implementation grill. After confirmation, the assistant revises the design documentation and marks the enhancement `accepted`.

## 6. Plan implementation

After the technical design is `accepted`, run:

```text
/plan-implementation
```

The assistant produces a plan from the technical design documentation. That plan is the execution of the design. The design should already contain the code, prior documents, and artifacts needed for the implementation.

The assistant returns the plan and stops before editing files.

## 7. Implement

After the plan exists, run:

```text
/implement-from-design
```

Implement by following that plan and the design.

During implementation:

- If applicable, create or enhance tests.
- Use an appropriate level of linting and related checks for the code, without overkill.
- Review the code and provide recommendations based on coding standards.

Use this branch name:

```text
tech-design/<sequence>
```

Example:

```text
tech-design/001
```

`sequence` matches the technical design enhancement being implemented. One branch maps to one enhancement.

## 8. Grill the implementation

After implementation, run:

```text
/grill-implementation
```

This is a code review to ensure the implementation meets the requirements and aligns with the design.

### How the grill works

The assistant interviews in rounds until there is a shared understanding.

- It maps the review as a decision tree.
- Each round asks every question that can be asked now.
- Each question is numbered and includes a recommended answer.
- Answer `yes` to accept the recommendation.
- The assistant looks up facts from the implementation, requirements, technical design, and tests.
- Decisions stay with you.
- The assistant does not act until you confirm a shared understanding.

Example reply:

```text
Q1 yes
Q2 no: keep the current write path
Q3 yes
```

The grill also checks, if applicable, that the design and implementation include creating or enhancing tests, and it reviews the code against coding standards.

### After the grill

1. The assistant recommends the changes.
2. Confirm the recommendations.
3. The assistant fixes those changes.
4. Run `/update-implementation-docs`.
5. Run `/create-pull-request`.

## 9. Implementation documentation

After implementation grill and confirmed fixes, run:

```text
/update-implementation-docs
```

This creates or updates:

```text
.docs/implementation/
```

This documentation is the current state of the system. It should contain:

- A logical breakdown of the application in the repository
- How the application works from a technical perspective
- The same type of diagrams and flows as the design, based on the current or latest state of the application

## 10. Pull request

After implementation grill and after the implementation documentation, run:

```text
/create-pull-request
```

The pull request should contain:

- A logical description of what changed
- The results of the implementation grill
- A reference to the design docs, including `sequence`, `date`, and `title`

Use branch name `tech-design/<sequence>`.

## 11. Bug-fix shortcut

Use `/fix-bug` when the change restores intended behavior.

```text
/fix-bug
```

Provide the bug report: expected behavior, actual behavior, and reproduction.

The command writes the next `.docs/tech-design/<sequence>/`, including the enhancement `README.md` and the repository history, self-grills the design, keeps the plan in the run, implements on `tech-design/<sequence>`, self-grills the implementation, updates `.docs/implementation/`, and creates the pull request. Self-grill answers are stored in `.docs/tech-design/<sequence>/grill.md`. Invoking `/fix-bug` authorizes creating the pull request.

It stops and names the next interactive command when the request is not a bug fix, expected behavior is unclear, a grill question has no grounded recommendation, the fix needs a product decision, data-model change, or cross-repo contract change, or tests cannot show the bug or the fix.

`/fix-bug` does not merge.

## 12. Where work happens

Run the commands in the repository being designed or implemented. The technical design is stored in that repository at `.docs/tech-design/<sequence>/`, with repository history at `.docs/tech-design/README.md`. The current-state documentation is stored in that repository at `.docs/implementation/`.

This `red-rover-development` repository holds the standards, skills, and commands. It is not the place for product implementation.
