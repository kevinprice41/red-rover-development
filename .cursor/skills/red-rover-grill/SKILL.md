---
name: red-rover-grill
description: Grills a Red Rover implementation against the requirements and technical design. Use when reviewing whether implementation meets the requirements, aligns with the design, or when the user runs grill-implementation.
---

# Grill implementation

Follow [standards/04-grill-implementation.md](references/04-grill-implementation.md).

## Review

Have a code review to ensure the implementation meets the requirements.

Grill the implementation to make sure it aligns with the design.

If applicable, check that the design and implementation include creating or enhancing tests.

Review the code and provide recommendations based on coding standards. Use an appropriate level of linting and related checks for the code, without overkill. Do not name a required language.

## Grill

Interview the user relentlessly until there is a shared understanding. Map this as a decision tree: every decision branches into the decisions that hang off it.

Work the tree in rounds. The frontier is every decision whose prerequisites are already settled: the questions that can be asked now without guessing at answers not yet heard. Ask the whole frontier in one round: number each question and give a recommended answer. Then wait for the user's answers before the next round.

Format a round like so:

```
❓ **Q1** - **<question title>**: <question body>

➡️ <recommended answer>

---

❓ **Q2** - **<question title>**: <question body>

➡️ <recommended answer>
```

Word each question so "yes" accepts the recommended answer.

Each round the user answers reshapes the tree. Recompute the frontier and ask the next round. A question whose answer depends on another question still open in this round belongs to a later round.

Finding facts is the reviewer's job. When a frontier question needs a fact from the implementation, requirements, technical design, or tests, look it up. Do not ask the user for anything that can be looked up. The decisions are the user's: put each to them and wait.

The grill is done when the frontier is empty: every branch visited, every fact looked up, nothing left silently assumed.

## After the grill

Report findings with file references, checks run and gaps in verification. Once the review is complete, recommend changes.

After confirmation, fix those changes.

Do implementation grill first, then implementation docs, and then the pull request.

Do not update `.docs/implementation/` and do not create the pull request. After the confirmed fixes, `update-implementation-docs` updates the current-state documentation.
