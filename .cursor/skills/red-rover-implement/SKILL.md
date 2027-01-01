---
name: red-rover-implement
description: Implements a Red Rover change from accepted technical design documentation and the implementation plan. Use when implementing, or when the user runs implement-from-design.
---

# Implement from design

Follow [standards/02-follow-design-documentation.md](references/02-follow-design-documentation.md).

## Implement

Implement by following the technical design documentation and the implementation plan.

Run this step only after that documentation exists at `.docs/tech-design/<sequence>/` with status `accepted`, after the repository enhancement history records that sequence, and after an implementation plan exists for that sequence.

Use branch name `tech-design/<sequence>`. One branch maps to one enhancement.

If applicable, create or enhance tests.

Use an appropriate level of linting and related checks for the code, without overkill. Review the code and provide recommendations based on coding standards. Do not name a required language.

Do not grill the implementation, do not write `.docs/implementation/`, and do not create the pull request.

After implementation, `grill-implementation` reviews the change.
