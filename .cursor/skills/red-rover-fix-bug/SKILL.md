---
name: red-rover-fix-bug
description: Runs the Red Rover standards as a bug-fix shortcut from the bug report through the pull request without interruption. Use when fixing a bug, or when the user runs fix-bug.
---

# Fix bug

Follow [standards/07-bug-fix-shortcut.md](references/07-bug-fix-shortcut.md), [standards/01-design-documentation.md](references/01-design-documentation.md), [standards/06-grill-design.md](references/06-grill-design.md), [standards/02-follow-design-documentation.md](references/02-follow-design-documentation.md), [standards/04-grill-implementation.md](references/04-grill-implementation.md), [standards/05-implementation-documentation.md](references/05-implementation-documentation.md), and [standards/03-consistent-pull-request.md](references/03-consistent-pull-request.md).

The seven interactive commands remain the default path. Use this skill only for a bug fix that restores intended behavior.

## Start

Ask for the bug report as part of the initial interaction. It needs expected behavior, actual behavior, and reproduction. It could be links or knowledge from the user.

Use the next `.docs/tech-design/<sequence>/` number and branch `tech-design/<sequence>`.

Invoking this skill is authorization to create the pull request. Do not merge.

## Steps

Run these steps in order, without interruption, unless a stop condition is met.

1. Write `.docs/tech-design/<sequence>/` with status `review`. Write the enhancement `README.md` with `sequence`, `date`, `title`, `baseline`, `status`, `supersedes` when replacing an earlier enhancement, and the bug report. Update `.docs/tech-design/README.md`. The bug-fix design can be shorter than a feature design. It still contains the bug report, current and intended behavior, cause, fix, files to change, diagrams for the failing and fixed flows, tests, and lint checks.
2. Self-grill the design against the requirements, current code, and current-state documentation. Do not wait for interview rounds. Auto-accept a recommended answer only when it is grounded in the bug report, current code, or tests. Write the answers to `.docs/tech-design/<sequence>/grill.md`. Apply the recommended design revisions and mark the enhancement `accepted` in the enhancement `README.md` and in `.docs/tech-design/README.md`.
3. Produce the implementation plan from the accepted design and keep it in this run. Do not write a separate plan file.
4. Implement by following the design and the plan. Create or enhance the tests named in the design. Run the lint and related checks named in the design.
5. Self-grill the implementation against the implementation, requirements, design, and tests. Do not wait for interview rounds. Auto-accept only grounded recommended answers. Update `.docs/tech-design/<sequence>/grill.md`. Apply the recommended fixes.
6. Update `.docs/implementation/` as the current state of the system.
7. Create the pull request on `tech-design/<sequence>`. The body contains what changed, the recorded grill results, a reference to the design docs, including `sequence`, `date`, and `title`, and a statement that the change used the bug-fix shortcut.

Use the existing step skills' artifact rules. Do not use their pause rules.

## Stop conditions

Continue only while the change remains a bug fix. Stop and name the next interactive command when:

- The request adds behavior, rather than restoring intended behavior
- Expected behavior is unclear
- A grill question has no recommended answer grounded in the bug report, current code, or tests
- The fix needs a product decision, data-model change, or cross-repo contract change
- Tests cannot show the bug or the fix

When the shortcut stops, leave completed artifacts in place. If the design documentation already exists, keep the enhancement `README.md` and `.docs/tech-design/README.md` in sync with the current status.
