# Standards

These are the Red Rover development standards.

Work in this order:

1. Produce the technical design documentation.
2. Grill the technical design.
3. Plan implementation from that documentation.
4. Implement by following the design and the plan.
5. Grill the implementation.
6. Update implementation documentation.
7. Create the pull request.

The seven interactive commands are the default path. `/fix-bug` is the modified uninterrupted path for a bug fix. Follow [07-bug-fix-shortcut.md](07-bug-fix-shortcut.md).

The implementation plan executes the technical design documentation. The plan is not a substitute for that documentation.

Each repository records logical enhancements in sequence at `.docs/tech-design/<sequence>/`. Sequence orders the history. Date, title, and status are recorded on every enhancement.

1. [Design documentation must exist](01-design-documentation.md)
2. [Development should be done by following the design documentation](02-follow-design-documentation.md)
3. [Implementation should create a consistent pull request](03-consistent-pull-request.md)
4. [Grill implementation to make sure it aligns with the design](04-grill-implementation.md)
5. [Implementation documentation should exist to represent the current state of the repository](05-implementation-documentation.md)
6. [Grill the technical design before planning](06-grill-design.md)
7. [Bug-fix shortcut](07-bug-fix-shortcut.md)
