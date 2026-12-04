"""DAG validation and deterministic topological ordering."""
from heapq import heappop, heappush

class InvalidWorkflow(ValueError):
    pass

def topological_order(tasks: list[dict]) -> list[str]:
    """O((V+E) log V) time and O(V+E) space."""
    if not isinstance(tasks, list) or not tasks:
        raise InvalidWorkflow("Tasks must be a non-empty list")
    by_id = {}
    for task in tasks:
        if not isinstance(task, dict) or not isinstance(task.get("id"), str) or not task["id"]:
            raise InvalidWorkflow("Every task needs a non-empty string id")
        if task["id"] in by_id:
            raise InvalidWorkflow("Duplicate task id")
        if task.get("kind") not in ("classify", "extract"):
            raise InvalidWorkflow("Unsupported task kind")
        if not isinstance(task.get("text"), str) or len(task["text"]) > 10000:
            raise InvalidWorkflow("Invalid task text")
        by_id[task["id"]] = task
    edges = {key: [] for key in by_id}
    indegree = {key: 0 for key in by_id}
    for task in tasks:
        dependencies = task.get("depends_on", [])
        if not isinstance(dependencies, list) or len(set(map(str, dependencies))) != len(dependencies):
            raise InvalidWorkflow("Invalid dependencies")
        for dependency in dependencies:
            if not isinstance(dependency, str) or dependency not in by_id:
                raise InvalidWorkflow("Unknown dependency")
            edges[dependency].append(task["id"])
            indegree[task["id"]] += 1
    ready = []
    for key, degree in indegree.items():
        if degree == 0:
            heappush(ready, key)
    result = []
    while ready:
        key = heappop(ready)
        result.append(key)
        for follower in edges[key]:
            indegree[follower] -= 1
            if indegree[follower] == 0:
                heappush(ready, follower)
    if len(result) != len(by_id):
        raise InvalidWorkflow("Circular dependency detected")
    return result
