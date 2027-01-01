# Grill the technical design before planning

## Standard

Grill the technical design before planning.

## Order

Run this grill after the technical design documentation exists at `.docs/tech-design/<sequence>/` with status `review`, and after the repository enhancement history records that sequence.

Do not plan or implement until the grill has marked the enhancement `accepted`.

## Details

Have a design review to ensure the technical design meets the requirements and fits the current solution.

Command: `grill-technical-design`

Skill: `red-rover-grill-design`

Follow the grill strategy of interviewing in rounds until there is a shared understanding:

- Map the review as a decision tree.
- Ask each round as numbered questions with a recommended answer.
- Look up facts from the requirements, technical design, current code, and current-state documentation.
- Leave decisions to the user.
- Do not act until the user confirms a shared understanding.

Check that the design documentation contains the required references, diagrams, specifics, tests, and lint recommendations from [01-design-documentation.md](01-design-documentation.md).

Once the grill command is completed, recommend the changes. After confirmation, revise the design documentation and mark the enhancement `accepted` in the enhancement `README.md` and in `.docs/tech-design/README.md`.

After the design is accepted, `plan-implementation` produces a plan that executes it.
