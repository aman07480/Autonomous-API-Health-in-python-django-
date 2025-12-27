# health_engine.py
from .models import APIMetric
from django.utils.timezone import now, timedelta

def calculate_health_score():
    last_5_min = now() - timedelta(minutes=5)
    metrics = APIMetric.objects.filter(created_at__gte=last_5_min)

    if not metrics.exists():
        return 100

    avg_latency = metrics.aggregate(avg=models.Avg('response_time_ms'))['avg']
    error_rate = metrics.filter(status_code__gte=500).count() / metrics.count()

    score = 100
    if avg_latency > 1000:
        score -= 30
    if error_rate > 0.05:
        score -= 40

    return max(score, 0)
