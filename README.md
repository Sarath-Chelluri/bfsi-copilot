# BFSI Copilot

A milestone-driven Python project for building a production-oriented Banking, Financial Services and Insurance (BFSI) intelligence copilot. The long-term goal is to support financial research, regulatory intelligence and evidence-based analysis using AI. The current implementation focuses on the software engineering foundations for case management.

## Current status

**Stage 0 — Software Engineering Foundations | Milestone 0.1**

The in-memory case management layer is implemented and has passed code review. Final local test execution is required to confirm milestone completion. AI capabilities and HTTP endpoints are not implemented yet.

## Implemented features

- Create financial case records with automatically generated integer IDs.
- Retrieve a case by ID or list all cases.
- Update case status according to defined business rules.
- Validate creation inputs and status values using Pydantic v2.
- Reject duplicate IDs without overwriting existing records.
- Handle missing cases and invalid status transitions with domain-specific exceptions.
- Verify business rules and record preservation through automated unit tests.

## Technology stack

| Technology | Purpose |
| --- | --- |
| Python 3.12+ | Application development |
| Pydantic v2 | Data models and input validation |
| pytest | Automated unit testing |
| uv | Dependency management and reproducible lockfile |
| Git | Version control |

## Project structure

```text
bfsi-copilot/
├── app/
│   ├── core/
│   │   ├── config.py
│   │   ├── exceptions.py
│   │   └── logging.py
│   ├── models/
│   │   └── cases.py
│   ├── repositories/
│   │   └── case_repository.py
│   ├── services/
│   │   └── case_services.py
│   └── main.py
├── tests/
│   ├── test_config.py
│   ├── test_models.py
│   ├── test_repositories.py
│   └── test_services.py
├── pyproject.toml
├── uv.lock
└── README.md
```

Configuration, logging and application entry-point files are scaffolding for subsequent milestones. Package initializer files are omitted from the diagram for brevity.

## Architecture

```mermaid
flowchart TD
    Caller[Python caller] --> Service[CaseService]
    Service --> Repository[CaseRepository]
    Repository --> Storage[(In-memory dictionary)]
    Service -. uses .-> Models[Pydantic models]
    Repository -. uses .-> Models
    Service -. raises .-> Exceptions[Domain exceptions]
```

- **Models:** Define case creation inputs, response records and status update inputs.
- **Repository:** Handles in-memory storage, retrieval and updates.
- **Service:** Implements ID generation, business rules and domain error handling. Receives its repository through constructor dependency injection.
- **Core:** Contains shared domain exceptions.
- **Tests:** Verify model validation, repository operations and service behaviour.

## Data models

| Model | Responsibility |
| --- | --- |
| `CaseCreate` | Accepts company name, fiscal year and description |
| `CaseResponse` | Represents a stored case with ID, company details, status and risk score |
| `CaseStatusUpdate` | Accepts the requested case status |

Creation inputs require a non-empty company name, a fiscal year of at least 2000 and a description of at least 10 characters. New cases start with status `Pending` and risk score `0`.

## Business rules

### Case status transitions

| Current status | Pending | Reviewing | Completed |
| --- | --- | --- | --- |
| Pending | Allowed | Allowed | Rejected |
| Reviewing | Rejected | Allowed | Allowed |
| Completed | Rejected | Rejected | Allowed |

```mermaid
stateDiagram-v2
    [*] --> Pending
    Pending --> Reviewing
    Reviewing --> Completed
    Pending --> Pending
    Reviewing --> Reviewing
    Completed --> Completed
```

Same-status updates are permitted. Invalid transitions must leave the original case unchanged. Successful status updates must preserve unrelated fields.

### Domain exceptions

| Exception | Condition |
| --- | --- |
| `DuplicateCaseError` | A case with the generated ID already exists |
| `CaseNotFoundError` | The requested case does not exist |
| `InvalidStatusTransitionError` | The requested status transition is prohibited |

## Getting started

### Prerequisites

- Python 3.12 or newer
- uv
- Git (for cloning and version control)

From the project root, install the locked dependencies:

```bash
uv sync --locked
```

### Running tests

```bash
uv run pytest -v
```

The current application is a Python service layer, not an HTTP server. The automated tests are the primary way to exercise its functionality.

## Testing and milestone acceptance

The test suite covers model validation, repository CRUD operations (create, read and update), empty repositories, ID generation, domain exceptions and all nine status transition combinations.

Milestone 0.1 acceptance checks:

- Duplicate ID conflict preserves the original record and record count.
- Unknown IDs produce the expected domain error.
- Listing cases returns actual response records.
- Rejected status transitions do not mutate the case.
- Successful status updates preserve unrelated fields.

The latest test corrections have been reviewed. Run the complete suite to confirm the final pass count before marking the milestone complete.

## Current limitations

- Records are stored in memory and are lost when the process exits.
- ID generation uses a service-local counter and is not safe across concurrent requests or multiple service instances.
- No database persistence, migrations or transaction management.
- No HTTP endpoints, authentication or authorization.
- No production logging, configuration validation, container deployment or CI pipeline verified at this stage.
- Risk scores are initialized to zero; risk analysis is not implemented.
- LLM integration, retrieval-augmented generation (RAG), Text-to-SQL, MCP and LangGraph workflows are planned capabilities, not current features.

## Development roadmap

| Milestone | Scope | Status |
| --- | --- | --- |
| 0.1 | Verify existing software engineering foundations | Code review passed; final tests pending |
| 0.2 | HTTP and concurrency | Planned |
| 0.3 | PostgreSQL and transactions | Planned |
| 0.4 | Reproducible service | Planned |

Later stages will introduce LLM applications, hybrid RAG, Text-to-SQL, tool integration, agentic workflows, evaluation, security and production deployment.

## Learning outcomes

This milestone practises layered architecture, separation of concerns, dependency injection, Pydantic validation, domain exceptions, pytest fixtures, parametrization, context managers and state preservation testing using independent model snapshots.

