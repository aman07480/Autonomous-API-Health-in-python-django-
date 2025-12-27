# models.py
from django.db import models

class APIMetric(models.Model):
    endpoint = models.CharField(max_length=255)
    response_time_ms = models.FloatField()
    status_code = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)
