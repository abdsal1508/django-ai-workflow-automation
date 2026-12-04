"""Local rule-based text processing, not a generative AI integration."""
import re
from .algorithms import topological_order
KEYWORDS = {"order": ("order", "purchase", "checkout"), "support": ("error", "help", "broken")}

def classify(text: str) -> str:
    tokens = set(re.findall(r"[a-z]+", text.lower()))
    for category, words in KEYWORDS.items():
        if tokens.intersection(words):
            return category
    return "other"

def extract(text: str) -> dict:
    return {"emails": sorted(set(re.findall(r"[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}", text)))}

def execute(tasks: list[dict]) -> dict:
    order = topological_order(tasks)
    indexed = {task["id"]: task for task in tasks}
    output = {}
    for task_id in order:
        task = indexed[task_id]
        output[task_id] = classify(task["text"]) if task["kind"] == "classify" else extract(task["text"])
    return {"order": order, "results": output}
