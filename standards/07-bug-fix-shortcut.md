# Bug-fix shortcut

## Standard

A bug fix can use a modified uninterrupted path through the standards.

## Order

The seven interactive commands remain the default path.

`/fix-bug` is the shortcut for a bug fix. It runs the same seven steps on its own, from the bug report through the pull request, without interruption.

Command: `fix-bug`

Skill: `red-rover-fix-bug`

## Details

The bug report is the requirements artifact. It needs expected behavior, actual behavior, and reproduction. It could be links or knowledge from the user.

`/fix-bug` still produces the standards artifacts:

1. Technical design at `.docs/tech-design/<sequence>/`, with the enhancement `README.md` and an updated `.docs/tech-design/README.md`
2. Design grill, recorded in `.docs/tech-design/<sequence>/grill.md`
3. Implementation plan, kept in the `/fix-bug` run
4. Implementation on branch `tech-design/<sequence>`
5. Implementation grill, recorded in `.docs/tech-design/<sequence>/grill.md`
6. Current-state documentation at `.docs/implementation/`
7. Pull request

Use the next sequence number. Record `sequence`, `date`, `title`, `baseline`, `status`, `supersedes` when replacing an earlier enhancement, and the bug report in the enhancement `README.md`. Update `.docs/tech-design/README.md` when the enhancement is created and whenever its status changes. Do not write a separate plan file.

Both grills still happen. Do not wait for interview rounds. Auto-accept a recommended answer only when that recommendation is grounded in the bug report, current code, or tests. Apply the recommended revisions or fixes and continue.

Invoking `/fix-bug` is authorization to create the pull request. Do not merge.

## Stop conditions

Continue without interruption only while the change remains a bug fix. Stop and name the next interactive command when:

- The request adds behavior, rather than restoring intended behavior
- Expected behavior is unclear
- A grill question has no recommended answer grounded in the bug report, current code, or tests
- The fix needs a product decision, data-model change, or cross-repo contract change
- Tests cannot show the bug or the fix

When the shortcut stops, leave completed artifacts in place.
