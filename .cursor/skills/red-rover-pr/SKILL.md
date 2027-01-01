---
name: red-rover-pr
description: Creates a consistent Red Rover pull request after implementation grill and implementation documentation. Use when opening the pull request, or when the user runs create-pull-request.
---

# Create pull request

Follow [standards/03-consistent-pull-request.md](references/03-consistent-pull-request.md).

## Pull request

Run this step only after implementation grill and after `.docs/implementation/` represents the current state.

When authorized, create a proper comprehensive pull request using branch name `tech-design/<sequence>`.

The pull request should contain:

- A logical description of what changed.
- The results of the implementation grill.
- A reference to the design docs, including `sequence`, `date`, and `title`.

One branch maps to one enhancement.
