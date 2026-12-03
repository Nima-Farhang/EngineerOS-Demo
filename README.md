# EngineerOS Demo

> **Repository description:** A runnable, clean-room demonstration of how to use
> coding agents in a controlled engineering workflow—from codebase understanding
> and requirements through review and safe handoff—without autonomous edits or
> deployment.

EngineerOS demonstrates the engineering operating model behind AI-assisted
delivery: an agent investigates an unfamiliar project, traces a requirement,
surfaces ambiguity for human decisions, designs the smallest compatible change,
prepares ticket-local proposals and validation, and passes through independent
review and rollback-ready handoff. The authoritative project source is never
silently changed.

## Recruiter route — two minutes

1. **The outcome:** see how AI can accelerate engineering work while keeping
   evidence, review, and release ownership with people.
2. **The proof:** run the compact sample pipeline, then follow one completed
   ticket from requirement to independently reviewed proposal and rollback plan.
3. **Start here:** [five-minute recruiter walkthrough](EngineerOS/docs/portfolio-walkthrough.md#five-minute-recruiter-walkthrough).

**What this signals:** platform thinking, practical AI engineering, software
delivery controls, and the ability to turn ambiguous work into an auditable,
testable change.

All names, systems, data, rules, thresholds, regions, and tickets in this
repository are synthetic and independently written. Nothing here represents an
employer, client, customer, production environment, or internal system.

## The problem it demonstrates

Coding agents can produce changes quickly, but speed alone does not make work
reviewable or safe. EngineerOS makes the reasoning and control points visible:

- current behavior is grounded in project code;
- facts are separated from inference and assumption;
- ambiguity is resolved by a human before design;
- implementation stays isolated from authoritative source;
- generated tests are not misrepresented as executed evidence;
- an independent review gates release guidance; and
- transfer, execution, source control, and release remain human decisions.

This demonstrates engineering judgment, not autonomous production deployment.

EngineerOS has two first-class modes:

- **Question Mode:** read-only investigation of current project behavior.
- **Ticket Mode:** staged understanding, design, ticket-local proposal,
  generated validation, independent review, and handoff guidance.

## Repository layout

```text
EngineerOS-Demo/
├── EngineerOS/                         workstation and governance
│   ├── platform/                       source authority and safety rules
│   ├── workflows/                      staged ticket workflow
│   ├── docs/                           architecture and walkthroughs
│   └── workspaces/commerce-risk/
│       ├── knowledge/                  curated secondary context
│       ├── project-code/               source-location manifest only
│       └── tickets/                    templates and DEMO-001 artifacts
├── Sample-Projects/
│   └── commerce-risk/                  authoritative runnable sample source
└── .github/workflows/quality-gates.yml
```

EngineerOS lives alongside project source so more workspaces and projects can be
added without embedding authoritative code inside the workstation.

The reusable convention is `EngineerOS/workspaces/<workspace>/` paired with
`Sample-Projects/<project>/`. One complete workspace is enough to demonstrate
that model without manufacturing a second project.

## Architecture

```mermaid
flowchart LR
    P[Sample project code\nPrimary current-state authority]
    R[Approved fictional requirement]
    K[Curated workspace knowledge\nSecondary context]
    T[Ticket artifacts]
    H{Human checkpoints}
    Q[Ticket-local proposal and validation]
    G[Manual transfer guidance]

    P --> T
    R --> T
    K --> T
    T --> H
    H -->|requirements confirmed| T
    H -->|design approved| Q
    Q --> H
    H -->|review accepted| G
```

The source-authority order is project code, approved requirements, official
documentation, curated knowledge, completed-ticket precedent, generated
reference material, then general engineering knowledge. Conflicts are recorded,
not silently reconciled. See [architecture](EngineerOS/docs/architecture.md).

## Human-controlled workflow

```mermaid
flowchart TD
    A[1. Intake and understanding] --> B{Human confirms and resolves ambiguity}
    B --> C[2. Design]
    C --> D{Human approves design}
    D --> E[3. Ticket-local proposed changes]
    E --> F[4. Generated validation: Not Run]
    F --> G[5. Independent review]
    G -->|changes required| E
    G -->|ready| H[6. Manual transfer and rollback guidance]
    H --> I{Human decides transfer, test, Git, and release actions}
```

The reusable stage prompts are in [WORKFLOW.md](EngineerOS/WORKFLOW.md).

## DEMO-001 walkthrough

The fictional feature request asks for a configurable
`RISK_REPEAT_HIGH_VALUE_ORDERS` rule. During intake, a deliberate ambiguity was
surfaced: whether an order cancelled after completion remains eligible. A human
decided that orders currently marked `CANCELLED` are excluded.

The approved design reuses the existing regional configuration and alert schema,
adds one set-based SQLite evaluator, and avoids a schema migration. Proposed
files remain under the ticket rather than in `Sample-Projects/commerce-risk/`.
Eleven feature tests were generated, an independent review found and resolved
two documentation/coverage gaps, and manual transfer/rollback guidance was
prepared. The proposed files are still `not_transferred`. A later authorized
isolated runner reported all 11 feature tests passing without modifying source;
human confirmation remains pending.

Here, `completed` means the EngineerOS workflow and handoff are complete. It
does not mean transfer, destination execution, commit, deployment, or release.

Start with:

- [Feature request](EngineerOS/workspaces/commerce-risk/tickets/completed/DEMO-001/source/feature-request.md)
- [Task understanding](EngineerOS/workspaces/commerce-risk/tickets/completed/DEMO-001/task-understanding.md)
- [Design](EngineerOS/workspaces/commerce-risk/tickets/completed/DEMO-001/design.md)
- [Independent review](EngineerOS/workspaces/commerce-risk/tickets/completed/DEMO-001/review.md)
- [Manual transfer and rollback](EngineerOS/workspaces/commerce-risk/tickets/completed/DEMO-001/release-and-rollback.md)

## Run the current sample

Requirements: Python 3 with its standard-library `sqlite3` module. No package
installation or external service is required.

From the repository root:

```bash
python EngineerOS/scripts/validate_repository.py
python Sample-Projects/commerce-risk/run_pipeline.py \
  --database /tmp/commerce-risk-demo.db \
  --monitoring-time 2026-01-15T12:00:00Z
```

The current authoritative baseline creates two alerts in the temporary
database. Tests require human-controlled local or approved CI execution and
human result confirmation:

```bash
cd Sample-Projects/commerce-risk
python -m unittest discover -s tests -v
```

Generated DEMO-001 validation and evidence-capture instructions are in the
[ticket test guide](EngineerOS/workspaces/commerce-risk/tickets/completed/DEMO-001/tests/README.md).
The one-command isolated validator is:

```bash
python EngineerOS/scripts/validate_ticket_proposal.py DEMO-001
```

It assembles and tests a temporary proposal tree and verifies authoritative
source hashes. The recorded 2026-08-14 run passed 4 baseline and 11 DEMO-001
tests with authoritative source unchanged. This is isolated temporary validation
only—not transfer or deployment—and still requires human confirmation.

## Explorer agents and local tooling

The workstation also includes two optional read-only explorer roles, backed by
deterministic Python commands: [documentation and database explorers](EngineerOS/.agents/README.md).
They operate on bundled fictional documentation and a human-approved synthetic
SQLite database, with no cloud accounts or external services.

Prepare an isolated environment using [local development setup](EngineerOS/.dev/README.md):

```sh
python EngineerOS/.dev/setup_dev.py
python EngineerOS/.dev/setup_dev.py --check
```

## Quality gates

The standard-library repository validator checks:

- required completed-ticket artifacts;
- manifest fields, referenced paths, and proposal isolation;
- generated-test `Not Run` evidence labels;
- emails, private/local URLs, credential shapes, and workplace confidentiality
  phrases;
- prohibited document/archive types and nested Git directories; and
- repository-local Markdown links.

Run it with:

```bash
python EngineerOS/scripts/validate_repository.py
```

The [GitHub Actions workflow](.github/workflows/quality-gates.yml) runs this gate
and the authoritative sample-project tests for pull requests and `main` pushes.

Automated checks detect concrete patterns; they cannot prove clean-room
provenance or the absence of proprietary ideas. They supplement human review.

## Clean-room provenance

EngineerOS reproduces general engineering workflow ideas, not a real company's
architecture. The commerce-risk sample was independently designed as a
fictional local system. This repository does not contain copied workplace source
code, renamed proprietary schemas, workplace documents, screenshots, production
architecture diagrams, real business thresholds, real tickets, real environment
configuration, customer/employee data, credentials, or lightly renamed
proprietary material.

That statement is a project boundary and human provenance claim; automated
scanning alone cannot prove it.

## Design tradeoffs and limitations

- SQLite and the Python standard library keep the demo inspectable and portable,
  but do not model production concurrency, scale, or operations.
- The sample rebuilds its database for reproducibility rather than preserving
  history.
- `ordered_at` is used because the compact model has no completion timestamp.
- Missing regional configuration yields no detection, matching current joins.
- Proposed changes require manual transfer; this is deliberate control, not a
  deployment mechanism.
- Static inspection and generated tests are not substitutes for human-executed
  evidence.

## Reviewer routes

- **Two-minute overview:** read this page through the architecture diagram to
  understand Platform, Workspace, Project Source, Ticket, and human control.
- **Five-minute interactive demo:** run repository validation and the sample
  pipeline, optionally followed by the isolated DEMO-001 validator.
- **Five-minute recruiter route:** read this page, run the sample command, then
  scan the [portfolio walkthrough](EngineerOS/docs/portfolio-walkthrough.md#five-minute-recruiter-walkthrough).
- **Fifteen-minute engineer route:** inspect source authority, DEMO-001 design,
  the proposal diff, validation matrix, review, and rollback guidance using the
  [engineer walkthrough](EngineerOS/docs/portfolio-walkthrough.md#fifteen-minute-engineer-walkthrough).

Ready-to-paste Question Mode and new-ticket prompts are in the
[usage guide](EngineerOS/docs/usage-guide.md).

## License

See [LICENSE](LICENSE). It covers the full repository, including `EngineerOS/`
and `Sample-Projects/`.
