from django.db import models
from django.utils import timezone

# Create your models here.
class Member(models.Model):
    firstname = models.CharField(max_length=255)
    lastname = models.CharField(max_length=255)
    phone = models.CharField(max_length=20, default="unknown")
    joined_date = models.DateTimeField(default=timezone.now)