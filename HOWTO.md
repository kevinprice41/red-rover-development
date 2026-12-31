# How to use Red Rover development

This repository holds the Cursor skills, commands, and standards for Red Rover development. Use it to design, implement, grill, document, and open a pull request in a consistent way.

The standards are the source of truth. The skills and commands tell Cursor how to follow those standards.

## 1. Install

Clone this repository, then run:

```bash
./scripts/setup.sh
```

That does two things:

- Links `.cursor/skills` to `~/.cursor/skills/red-rover`
- Links each file in `.cursor/commands` into `~/.cursor/commands`

Check the install:

```bash
./scripts/setup.sh --check
```

Remove the local install:

```bash
./scripts/uninstall.sh
```

Re-run `./scripts/setup.sh` after pulling changes. The links point at this checkout, so a pull updates the installed skills and commands.

If a command or skill does not appear in Cursor, reload the window.

## 2. What is in this repository

| Path | Purpose |
| --- | --- |
| [`standards/`](standards/) | The five development standards |
| [`.cursor/skills/`](.cursor/skills/) | Skills Cursor follows during design, implementation, and grill |
| [`.cursor/commands/`](.cursor/commands/) | Commands that start those workflows |
| [`scripts/setup.sh`](scripts/setup.sh) | Local install |
| [`scripts/uninstall.sh`](scripts/uninstall.sh) | Local uninstall |

### Standards

1. [Design documentation must exist](standards/01-design-documentation.md)
2. [Development should be done by following the design documentation](standards/02-follow-design-documentation.md)
3. [Implementation should create a consistent pull request](standards/03-consistent-pull-request.md)
4. [Grill implementation to make sure it aligns with the design](standards/04-grill-implementation.md)
5. [Implementation documentation should exist to represent the current state of the repository](standards/05-implementation-documentation.md)

### Commands and skills

| Start with | Skill Cursor follows | Use it to |
| --- | --- | --- |
| `/start-technical-design` | `technical-design` | Produce a versioned technical design |
| `/plan-implementation` | `implementation` | Produce a plan from the technical design |
| `/grill-implementation` | `grill-implementation` | Review the implementation against the requirements and design |

## 3. Development flow

Use this order:

1. Start a technical design.
2. Plan the implementation from that design.
3. Implement by following the design.
4. Grill the implementation.
5. After confirmation, fix recommended changes.
6. Update implementation documentation.
7. Create the pull request.

Design documentation is iterative. Implementation documentation is the current state of the system.

Do grill first, then implementation docs, and then the pull request.

## 4. Start a technical design

In the repository being designed, run:

```text
/start-technical-design
```

Cursor will walk the design process with you.

### Provide requirements

The location of requirements artifacts is not known in advance. At the start of the technical design, provide them as links or as knowledge.

Cursor will also review the existing implementation source code and implementation documents before producing the design.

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
.docs/tech-design/<design-id>/v<n>/
```

- `design-id` is a stable slug for one design subject. Related designs stay under that id.
- `v<n>` is an integer version. The first design is `v1`. A later revision is `v2`, `v3`, and so on.
- A published version is not overwritten.

Example:

```text
.docs/tech-design/document-write-path/v1/
.docs/tech-design/document-write-path/v2/
```

Each version records `design-id`, `version`, `supersedes` when it replaces an earlier version, and references to the requirements artifacts.

## 5. Plan and implement

After the technical design exists, run:

```text
/plan-implementation
```

Cursor produces a plan from the technical design. The design should already contain the code, prior documents, and artifacts needed for the implementation.

Then implement by following that design.

During implementation:

- If applicable, create or enhance tests.
- Use an appropriate level of linting and related checks for the code, without overkill.
- Review the code and provide recommendations based on coding standards.

Use this branch name:

```text
<design-id>/v<n>
```

Example:

```text
document-write-path/v1
```

`design-id` and `v<n>` match the technical design being implemented. One branch maps to one design version.

## 6. Grill the implementation

After implementation, run:

```text
/grill-implementation
```

This is a code review to ensure the implementation meets the requirements and aligns with the design.

### How the grill works

Cursor interviews in rounds until there is a shared understanding.

- It maps the review as a decision tree.
- Each round asks every question that can be asked now.
- Each question is numbered and includes a recommended answer.
- Answer `yes` to accept the recommendation.
- Cursor looks up facts from the implementation, requirements, technical design, and tests.
- Decisions stay with you.
- Cursor does not act until you confirm a shared understanding.

Example reply:

```text
Q1 yes
Q2 no: keep the current write path
Q3 yes
```

The grill also checks, if applicable, that the design and implementation include creating or enhancing tests, and it reviews the code against coding standards.

### After the grill

1. Cursor recommends the changes.
2. Confirm the recommendations.
3. Cursor fixes those changes.
4. Cursor updates `.docs/implementation/`.
5. Cursor creates the pull request.

## 7. Implementation documentation

After grill and confirmed fixes, create or update:

```text
.docs/implementation/
```

This documentation is the current state of the system. It should contain:

- A logical breakdown of the application in the repository
- How the application works from a technical perspective
- The same type of diagrams and flows as the design, based on the current or latest state of the application

## 8. Pull request

Create the pull request after grill and after the implementation documentation.

The pull request should contain:

- A logical description of what changed
- The results of the grill
- A reference to the design docs

Use branch name `<design-id>/v<n>`.

## 9. Where work happens

Run the commands in the repository being designed or implemented. The technical design is stored in that repository at `.docs/tech-design/<design-id>/v<n>/`. The current-state documentation is stored in that repository at `.docs/implementation/`.

This `red-rover-development` repository holds the standards, skills, and commands. It is not the place for product implementation.
