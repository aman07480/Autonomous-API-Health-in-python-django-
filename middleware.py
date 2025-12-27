# middleware.py
import time
from .models import APIMetric

class APIMetricsMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        start = time.time()
        response = self.get_response(request)
        duration = (time.time() - start) * 1000

        APIMetric.objects.create(
            endpoint=request.path,
            response_time_ms=duration,
            status_code=response.status_code
        )
        return response
