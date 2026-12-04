# API reference

Use HTTP Basic authentication with a local Django user. Use HTTPS outside localhost.

- GET /api/workflows/ — list owned workflows.
- POST /api/workflows/ — create with name and definition (task array).
- POST /api/workflows/{id}/run/ — execute an owned workflow.
- POST /api/product-copy/ — body: {"facts":"Brown leather bag, adjustable strap"}. Returns title, description and provider usage. Requires GEMINI_API_KEY. Limited to ten requests per hour per user using the configured Django cache.

Workflow tasks contain id, kind (classify or extract), text, and optional depends_on array. Invalid graphs return HTTP 400.
