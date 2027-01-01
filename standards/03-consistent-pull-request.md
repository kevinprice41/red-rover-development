# Implementation should create a consistent pull request

## Standard

Implementation should create a consistent pull request.

## Details

Once confirmed, create a proper comprehensive pull request.

Command: `create-pull-request`

Skill: `red-rover-pr`

The pull request should contain:

- A logical description of what changed.
- The results of the implementation grill.
- A reference to the design docs, including `sequence`, `date`, and `title`.

Create the pull request after implementation grill and after the implementation documentation.

Use this branch name so branches stay consistent:

```text
tech-design/<sequence>
```

- `sequence` is the same zero-padded enhancement number used in `.docs/tech-design/<sequence>/`.
- One branch maps to one enhancement.
