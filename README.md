# Django Workflow Automation Engine

A portfolio learning application for dependency-aware text processing workflows. Not affiliated with Gusti Leder. Text operations are **deterministic rules**, not a hosted AI model.

## Implemented
- Workflow CRUD subset: authenticated create/list endpoints, owner scoping.
- Directed acyclic graph (DAG) validation; unknown dependencies and cycles rejected.
- Deterministic Kahn topological sorting with a min-heap.
- Keyword-based classification and email extraction.
- Synchronous execution and persisted execution result.
- Algorithm unit tests and API tests.

## Installation
Requires Python 3.11+:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# Unix: source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
python manage.py test
```

## API
- GET `/api/workflows/` — list current user's workflows.
- POST `/api/workflows/` — create one.
- POST `/api/workflows/{id}/run/` — execute synchronously and save history.

Example POST body:

```json
{
  "name": "Support triage",
  "definition": [
    {"id":"classify","kind":"classify","text":"Please help with my order"},
    {"id":"extract","kind":"extract","text":"Email jane@example.com","depends_on":["classify"]}
  ]
}
```

Use a user created by `createsuperuser` with HTTP Basic Auth for **local demo only**; never transmit Basic Auth credentials without TLS.

## Algorithms
V tasks and E dependencies: topological ordering is O((V+E) log V) worst-case time with a min-heap, O(V+E) space. A hash-map indexes tasks for O(1) expected lookup.

## Optional AI and MySQL
Set GEMINI_API_KEY in your shell to enable POST /api/product-copy/. The endpoint requests structured JSON, limits input and output, and returns provider usage metadata. For MySQL install mysqlclient and set DB_ENGINE=mysql, DB_NAME, DB_USER, DB_PASSWORD, DB_HOST and DB_PORT. See [API](docs/api.md) and [schema](docs/schema.md).

## Limitations
AI-assisted portfolio sample. Runtime integration and live provider calls have not been verified. Execution is synchronous; no Celery or Docker required. Local cache throttling is not a distributed quota. Use HTTPS and a strong secret in deployment.
