from rest_framework import serializers
from .algorithms import InvalidWorkflow, topological_order
from .models import Workflow, Execution

class WorkflowSerializer(serializers.ModelSerializer):
    class Meta:
        model = Workflow
        fields = ["id", "name", "definition", "created_at"]
        read_only_fields = ["id", "created_at"]

    def validate_definition(self, value):
        if not isinstance(value, list) or len(value) > 100:
            raise serializers.ValidationError("Definition must have 1 to 100 tasks")
        try:
            topological_order(value)
        except (InvalidWorkflow, TypeError, ValueError) as exc:
            raise serializers.ValidationError(str(exc)) from exc
        return value

class ExecutionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Execution
        fields = ["id", "workflow", "status", "result", "created_at"]
