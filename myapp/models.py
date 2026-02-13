from django.db import models

# Create your models here.


class Tasklist(models.Model):
    name = models.CharField(max_length=200)
    description=models.TextField(max_length=300)