# Grill implementation to make sure it aligns with the design

## Standard

Grill implementation to make sure it aligns with the design.

## Details

Have a code review to ensure the implementation meets the requirements.

Command: `grill-implementation`

Skill: `red-rover-grill`

Follow the grill strategy of interviewing in rounds until there is a shared understanding:

- Map the review as a decision tree.
- Ask each round as numbered questions with a recommended answer.
- Look up facts from the implementation, requirements, technical design, and tests.
- Leave decisions to the user.
- Do not act until the user confirms a shared understanding.

If applicable, check that the design and implementation include creating or enhancing tests.

Review the code and provide recommendations based on coding standards. Use an appropriate level of linting and related checks for the code, without overkill. Do not name a required language in this standard.

Once the grill command is completed, recommend the changes. After confirmation, fix those changes.

Do implementation grill first, then implementation docs, and then the pull request.

After the confirmed fixes, `update-implementation-docs` updates the current-state documentation.
