import logging
from rest_framework.decorators import api_view, throttle_classes
from rest_framework.throttling import UserRateThrottle
from rest_framework.response import Response
from .llm import generate_description

logger = logging.getLogger(__name__)

class CopyThrottle(UserRateThrottle):
    rate = "10/hour"

@api_view(["POST"])
@throttle_classes([CopyThrottle])
def product_copy(request):
    text = request.data.get("facts")
    if not isinstance(text, str) or not text.strip() or len(text) > 4000:
        return Response({"error": "Provide 1–4000 characters of product facts"}, status=400)
    try:
        return Response(generate_description(text))
    except Exception as exc:
        logger.warning("product_copy_failed", extra={"error_type": type(exc).__name__})
        return Response({"error": "AI provider unavailable or invalid response"}, status=502)
