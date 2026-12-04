# Database schema

Django migrations define the schema. SQLite is the default local database; MySQL can be configured through environment variables.

| Table | Key | Relationships |
|---|---|---|
| auth_user | id | One user owns many workflows |
| workflows_workflow | id | owner_id references auth_user; definition stores validated task DAG JSON |
| workflows_execution | id | workflow_id references workflows_workflow; result stores execution output JSON |

Foreign keys are indexed by Django. Deleting a workflow cascades to its execution history. Product-copy requests are stateless and return provider usage metadata without storing product facts.
