# views.py
from rest_framework.views import APIView
from rest_framework.response import Response
from .health_engine import calculate_health_score

class APIHealthScoreView(APIView):
    def get(self, request):
        score = calculate_health_score()

        status = "HEALTHY"
        if score < 70:
            status = "DEGRADED"
        if score < 40:
            status = "CRITICAL"

        return Response({
            "health_score": score,
            "status": status
        })
