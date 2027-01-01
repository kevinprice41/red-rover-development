---
name: red-rover-plan
description: Plan or implement a Red Rover change from technical design documentation. When asked to plan, stop after the plan.
---

# Implementation

Follow [standards/02-follow-design-documentation.md](references/02-follow-design-documentation.md), [standards/03-consistent-pull-request.md](references/03-consistent-pull-request.md), and [standards/05-implementation-documentation.md](references/05-implementation-documentation.md).

## Plan

Produce a plan off of the technical design documentation.

Run this step only after that documentation exists at `.docs/tech-design/<sequence>/`, and after the repository enhancement history records that sequence.

The plan is the execution of the technical design documentation. Do not plan from a conversation, outline, or draft that has not been written as that documentation.

The technical design should already contain references to code, prior documents, and artifacts needed for the implementation.

If applicable, the implementation should include creating or enhancing tests.

Use an appropriate level of linting and related checks for the code, without overkill. Review the code and provide recommendations based on coding standards. Do not name a required language.

For a planning request, return the plan and stop before editing files.

## Current state

Implementation documentation should contain a logical breakdown of the application in the repository and how it works from a technical perspective. It should use the same type of diagrams and flows as the design represents, based on the current or latest state of the application.

Design documentation is iterative design. Implementation is the end current state.

## Close-out order

Do grill first, then implementation docs, and then the pull request.

After grill and confirmation, create or update the `.docs/implementation/` documentation that is a current state of the system.

When authorized, create a proper comprehensive pull request using branch name `tech-design/<sequence>`. The pull request should contain a logical description of what changed, the results of the grill, and a reference to the design docs.
