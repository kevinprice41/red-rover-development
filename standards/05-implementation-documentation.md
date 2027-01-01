# Implementation documentation should exist to represent the current state of the repository

## Standard

Implementation documentation should exist to represent the current state of the repository.

## Details

Implementation should always end with creating or updating the `.docs/implementation/` documentation that is a current state of the system.

Command: `update-implementation-docs`

Skill: `red-rover-docs`

Implementation documentation should contain a logical breakdown of the application in the repository and how it works from a technical perspective. It should use the same type of diagrams and flows as the design represents, based on the current or latest state of the application.

Design documentation is iterative design. Implementation is the end current state.

Do implementation grill first, then implementation docs, and then the pull request.

After the documentation exists, `create-pull-request` opens the pull request.
