from django.contrib.auth import get_user_model
from django.test import TestCase
from rest_framework.test import APIClient
from .algorithms import InvalidWorkflow, topological_order
from .engine import execute

class AlgorithmTests(TestCase):
    def test_topological_order(self):
        tasks = [{"id": "b", "kind": "extract", "text": "", "depends_on": ["a"]}, {"id": "a", "kind": "classify", "text": "New order"}]
        self.assertEqual(topological_order(tasks), ["a", "b"])
    def test_cycle_rejected(self):
        tasks = [{"id": "a", "kind": "classify", "text": "", "depends_on": ["b"]}, {"id": "b", "kind": "extract", "text": "", "depends_on": ["a"]}]
        with self.assertRaises(InvalidWorkflow):
            topological_order(tasks)
    def test_execution(self):
        result = execute([{"id": "mail", "kind": "extract", "text": "Email jane@example.com"}])
        self.assertEqual(result["results"]["mail"]["emails"], ["jane@example.com"])

class APITests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(username="demo", password="test-password-123")
        self.client = APIClient()
        self.client.force_authenticate(self.user)
    def test_create_and_run_workflow(self):
        payload = {"name": "Support triage", "definition": [{"id": "first", "kind": "classify", "text": "Please help"}]}
        response = self.client.post("/api/workflows/", payload, format="json")
        self.assertEqual(response.status_code, 201)
        run = self.client.post(f"/api/workflows/{response.data['id']}/run/")
        self.assertEqual(run.status_code, 201)
        self.assertEqual(run.data["result"]["results"]["first"], "support")
    def test_anonymous_access_denied(self):
        self.client.force_authenticate(user=None)
        self.assertIn(self.client.get("/api/workflows/").status_code, [401, 403])
