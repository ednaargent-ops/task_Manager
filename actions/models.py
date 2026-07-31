from django.db import models

# Create your models here.
class Task(models.Model):
    title = models.TextField()
    description = models.TextField()
    priority = models.CharField(max_length=15)
    duedate = models.DateField(blank=False)
    status = models.CharField(default="pending", max_length=25)
    created_at = models.DateTimeField( auto_now_add=True)