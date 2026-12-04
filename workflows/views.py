from django.shortcuts import get_object_or_404
from rest_framework import generics, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from .engine import execute
from .models import Workflow
from .serializers import WorkflowSerializer, ExecutionSerializer

class WorkflowListCreate(generics.ListCreateAPIView):
    serializer_class = WorkflowSerializer
    def get_queryset(self):
        return Workflow.objects.filter(owner=self.request.user).order_by("-created_at")
    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

@api_view(["POST"])
@permission_classes([IsAuthenticated])
def run_workflow(request, pk):
    workflow = get_object_or_404(Workflow, pk=pk, owner=request.user)
    result = execute(workflow.definition)
    execution = workflow.executions.create(status="completed", result=result)
    return Response(ExecutionSerializer(execution).data, status=status.HTTP_201_CREATED)
