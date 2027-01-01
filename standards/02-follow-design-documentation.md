# Development should be done by following the design documentation

## Standard

Development should be done by following the design documentation.

## Order

Plan implementation only after the technical design documentation exists at `.docs/tech-design/<sequence>/`, and after the repository enhancement history records that sequence.

The implementation plan is the execution of that documentation. Produce the plan from the design. Then implement by following the plan and the design.

Do not plan or implement from a conversation, outline, or draft that has not been written as the technical design documentation.

## Details

A command will produce a plan off of the technical design.

Command: `plan-implementation`

Skill: `red-rover-plan`

The technical design should already contain references to code, prior documents, and artifacts needed for the implementation.

If applicable, the implementation should include creating or enhancing tests.

Use an appropriate level of linting and related checks for the code, without overkill. Review the code and provide recommendations based on coding standards. Do not name a required language in this standard.

Design documentation is iterative design. Implementation is the end current state.

Do grill first, then implementation docs, and then the pull request.
