# Development should be done by following the design documentation

## Standard

Development should be done by following the design documentation.

## Order

Plan implementation only after the technical design documentation exists at `.docs/tech-design/<sequence>/`, after the repository enhancement history records that sequence, and after `grill-technical-design` has marked the enhancement `accepted`.

The implementation plan is the execution of that documentation. Produce the plan from the design. Then implement by following the plan and the design.

Do not plan or implement from a conversation, outline, or draft that has not been written as the technical design documentation.

## Details

A command will produce a plan off of the technical design.

Command: `plan-implementation`

Skill: `red-rover-plan`

A command will implement by following the design and the plan.

Command: `implement-from-design`

Skill: `red-rover-implement`

The technical design should already contain references to code, prior documents, and artifacts needed for the implementation.

If applicable, the implementation should include creating or enhancing tests.

Use an appropriate level of linting and related checks for the code, without overkill. Review the code and provide recommendations based on coding standards. Do not name a required language in this standard.

Design documentation is iterative design. Implementation is the end current state.

Do implementation grill first, then implementation docs, and then the pull request.
