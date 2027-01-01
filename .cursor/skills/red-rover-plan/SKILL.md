---
name: red-rover-plan
description: Plan a Red Rover change from accepted technical design documentation. Use when planning implementation, or when the user runs plan-implementation. Stop after the plan.
---

# Plan implementation

Follow [standards/02-follow-design-documentation.md](references/02-follow-design-documentation.md).

## Plan

Produce a plan off of the technical design documentation.

Run this step only after that documentation exists at `.docs/tech-design/<sequence>/`, after the repository enhancement history records that sequence, and after `grill-technical-design` has marked the enhancement `accepted`.

The plan is the execution of the technical design documentation. Do not plan from a conversation, outline, or draft that has not been written as that documentation.

The technical design should already contain references to code, prior documents, and artifacts needed for the implementation.

If applicable, the implementation should include creating or enhancing tests.

Use an appropriate level of linting and related checks for the code, without overkill. Review the code and provide recommendations based on coding standards. Do not name a required language.

Return the plan and stop before editing files.

After the plan exists, `implement-from-design` implements it.
