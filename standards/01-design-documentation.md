# Design documentation must exist

## Standard

Design documentation must exist.

## Details

Design documentation should require a reference to requirements artifacts that help drive design.

The location of requirements artifacts is not known in advance. They need to be provided as part of the initial interaction with the user on technical design. They could be links or knowledge from the user.

The technical design documentation should contain the following:

- An overview of the requirements.
- Detailed and comprehensive diagrams for each flow and solution.
- Specifics and code examples for what is required to change.
- A list of what is new and what is enhanced.
- If data models are changed, an entity diagram and details of the change.
- References to code, prior documents, and artifacts needed for the implementation.
- If applicable, creating or enhancing tests.
- Appropriate linting and related checks for the code, without overkill. Review the code and provide recommendations based on coding standards. Do not name a required language in this standard.

Design documentation is iterative design. Implementation is the end current state.

Store the technical design output in `.docs/tech-design`.

```text
.docs/tech-design/<design-id>/v<n>/
```

- `design-id` is a stable slug for one design subject. Related work stays under that same id.
- `v<n>` is an integer version. The first design for a subject is `v1`. A later revision is `v2`, `v3`, and so on.
- A published version is not overwritten. A change creates the next version.
- The path `.docs/tech-design/<design-id>/v<n>/` is the unique identity of that design output.
- Each version records `design-id`, `version`, `supersedes` when it replaces an earlier version, and references to the requirements artifacts that drove the design.

A command to start a technical design will walk this process with the user so it can provide references and details concerning the technical design.

Command: `start-technical-design`

The skill also talks about reviewing the existing implementation source code and code implementation documents to get an understanding of the current solution before producing the design.

Skill: `technical-design`
