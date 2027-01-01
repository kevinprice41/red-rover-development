---
name: red-rover-grill-design
description: Grills a Red Rover technical design against the requirements and current solution. Use when reviewing a technical design, or when the user runs grill-technical-design.
---

# Grill technical design

Follow [standards/06-grill-design.md](references/06-grill-design.md) and [standards/01-design-documentation.md](references/01-design-documentation.md).

## Review

Have a design review to ensure the technical design meets the requirements and fits the current solution.

Run this step only after `.docs/tech-design/<sequence>/` exists with status `review`, and after the repository enhancement history records that sequence.

Check that the design documentation contains the required references, diagrams, specifics, tests, and lint recommendations.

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

Finding facts is the reviewer's job. When a frontier question needs a fact from the requirements, technical design, current code, or current-state documentation, look it up. Do not ask the user for anything that can be looked up. The decisions are the user's: put each to them and wait.

The grill is done when the frontier is empty: every branch visited, every fact looked up, nothing left silently assumed.

## After the grill

Report findings with file references. Once the review is complete, recommend changes.

After confirmation, revise the design documentation and mark the enhancement `accepted` in the enhancement `README.md` and in `.docs/tech-design/README.md`.

Do not plan or implement. After the design is accepted, `plan-implementation` produces a plan that executes it.
