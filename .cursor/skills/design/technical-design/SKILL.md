---
name: technical-design
description: Produces Red Rover technical design documentation. Use when starting, writing, or reviewing a technical design, or when the user runs start-technical-design.
---

# Technical design

Follow [standards/01-design-documentation.md](../../../../standards/01-design-documentation.md).

## Before producing the design

Ask the user for the requirements artifacts as part of the initial interaction. They could be links or knowledge from the user.

Review the existing implementation source code and code implementation documents to get an understanding of the current solution before producing the design.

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

## Storage

Store the technical design output in `.docs/tech-design/<design-id>/v<n>/`.

- `design-id` is a stable slug for one design subject.
- `v<n>` is an integer version. Do not overwrite a published version.
- Record `design-id`, `version`, `supersedes` when replacing an earlier version, and references to the requirements artifacts that drove the design.
