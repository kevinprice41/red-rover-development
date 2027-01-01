---
name: red-rover-design
description: Produces Red Rover technical design documentation. Use when starting or writing a technical design, or when the user runs start-technical-design.
---

# Technical design

Follow [standards/01-design-documentation.md](references/01-design-documentation.md).

## Order

Produce the technical design documentation first.

The required output is the documentation stored at `.docs/tech-design/<sequence>/`. Write that documentation for review, with status `review`.

A conversation, outline, or implementation plan is not the technical design. Do not produce an implementation plan, and do not implement, until that documentation exists and `grill-technical-design` has marked the enhancement `accepted`.

After the documentation exists, `grill-technical-design` reviews it.

## Before producing the design

Ask the user for the requirements artifacts as part of the initial interaction. They could be links or knowledge from the user.

Review the existing implementation source code and code implementation documents to get an understanding of the current solution before producing the design.

Read `.docs/tech-design/README.md` when it exists, so the new enhancement takes the next sequence number and continues the application change history.

## Design documentation

Design documentation should require a reference to requirements artifacts that help drive design.

The technical design documentation should contain the following:

- An overview of the requirements.
- Detailed and comprehensive diagrams for each flow and solution.
- Specifics and code examples for what is required to change.
- A list of what is new and what is enhanced.
- If data models are changed, an entity diagram and details of the change.
- References to code, prior documents, and artifacts needed for the implementation.
- If applicable, creating or enhancing tests.
- Appropriate linting and related checks for the code, without overkill. Review the code and provide recommendations based on coding standards. Do not name a required language.

## Storage and versioning

Store the technical design output in `.docs/tech-design/<sequence>/`.

- `sequence` is the next zero-padded integer in `.docs/tech-design/README.md`: `001`, `002`, `003`.
- Do not use `v1`, `v2`, or a subject slug as the folder identity.
- Do not overwrite a published enhancement. A later change takes the next sequence number.
- Record `sequence`, `date`, `title`, `baseline`, `status`, `supersedes` when replacing an earlier enhancement, and references to the requirements artifacts that drove the design.
- Update `.docs/tech-design/README.md` with the repository enhancement history.
