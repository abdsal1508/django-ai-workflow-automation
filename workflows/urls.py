from django.urls import path
from .views import WorkflowListCreate, run_workflow
urlpatterns = [path("workflows/", WorkflowListCreate.as_view()), path("workflows/<int:pk>/run/", run_workflow)]
