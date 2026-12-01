from django.db import models
from django.conf import settings

# Create your models here.
class Calendar(models.Model):
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    headline = models.CharField(max_length=30)
    description = models.CharField(max_length=300)

class Event(models.Model):
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    calendar = models.ForeignKey(Calendar, on_delete=models.CASCADE)
    headline = models.CharField(default="Meeting", max_length=30)
    description = models.CharField(default="Description", max_length=300)
    start_date = models.DateTimeField(default=None)
    end_date = models.DateTimeField(default=None)
    private = models.BooleanField(default=False)

class Share(models.Model):
    calendar = models.ForeignKey(Calendar, on_delete=models.CASCADE)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    created_at = models.DateField(auto_now_add=True)
