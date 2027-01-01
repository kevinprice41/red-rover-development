# Design documentation must exist

## Standard

Design documentation must exist.

## Order

Produce the technical design documentation first.

The required output of technical design is the documentation stored at `.docs/tech-design/<sequence>/`. That documentation is the artifact `grill-technical-design` reviews.

A conversation, outline, or implementation plan is not the technical design. Do not produce an implementation plan, and do not implement, until that documentation exists and the grill has marked the enhancement `accepted`.

After the technical design is accepted, `plan-implementation` produces a plan that executes that documentation.

## Versioning

Each repository versions its technical design history as a sequence of logical enhancements.

These documents are enhancements to the application. They are not versions of the repository. Do not use `v1`, `v2`, or a subject slug as the lasting identity.

```text
.docs/tech-design/
  README.md
  001/
    README.md
    design.md
  002/
    README.md
    design.md
```

### Sequence

- `sequence` is a zero-padded integer that increases by one for each new enhancement in that repository: `001`, `002`, `003`.
- The path `.docs/tech-design/<sequence>/` is the unique identity of that enhancement.
- A published enhancement is not overwritten. A later change, including a revision of an earlier concern, takes the next sequence number and points back to the earlier enhancement.
- Sequence is the order of application changes in the repository.

### Date, title, and status

Each enhancement records:

- `sequence`
- `date`, the day the enhancement was designed, as `YYYY-MM-DD`
- `title`, the human name of the change
- `baseline`, the application state the design starts from
- `status`: `review`, `accepted`, `implemented`, or `superseded`
- `supersedes`, when this enhancement replaces an earlier one
- references to the requirements artifacts that drove the design

Date is recorded on every enhancement. Date does not replace sequence as the order key. Two enhancements can share a date.

Title is stored in the documents and in the repository history. Title is not the folder identity.

### Repository history

`.docs/tech-design/README.md` lists every enhancement in sequence order.

| sequence | date | title | status |
| --- | --- | --- | --- |
| `001` | 2027-01-01 | Kubernetes namespace structure | review |
| `002` | later | next logical enhancement | |
| `003` | later | later change, including a revision of an earlier concern | |

When an enhancement is superseded, keep the old folder in place, mark it `superseded`, and point the repository history at the later sequence.

Each repository keeps its own sequence. An enhancement in one repository can reference the matching enhancement in another.

## Details

Design documentation should require a reference to requirements artifacts that help drive design.

The location of requirements artifacts is not known in advance. They need to be provided as part of the initial interaction with the user on technical design. They could be links or knowledge from the user.

The technical design documentation should contain the following:

- An overview of the requirements.
- Detailed and comprehensive diagrams for each flow and solution.
- Specifics and code examples for what is required to change.
- A list of what is new and what is enhanced.
- If data models are changed, an entity diagram and details of the change.
- References to code, prior documents, and artifacts needed for the implementation.
- If applicable, creating or enhancing tests.
- Appropriate linting and related checks for the code, without overkill. Review the code and provide recommendations based on coding standards. Do not name a required language in this standard.

Design documentation is iterative design. Implementation is the end current state.

Store the technical design output in `.docs/tech-design`.

A command to start a technical design will walk this process with the user so it can provide references and details concerning the technical design, then write the documentation and update the repository enhancement history.

Command: `start-technical-design`

The skill also talks about reviewing the existing implementation source code and code implementation documents to get an understanding of the current solution before producing the design.

Skill: `red-rover-design`

After the documentation exists, `grill-technical-design` reviews it. Follow [06-grill-design.md](06-grill-design.md).
