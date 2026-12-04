from django.urls import path
from .views import WorkflowListCreate, run_workflow
from .ai_views import product_copy
urlpatterns = [
    path("workflows/", WorkflowListCreate.as_view()),
    path("workflows/<int:pk>/run/", run_workflow),
    path("product-copy/", product_copy),
]
