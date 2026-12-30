from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Book(models.Model):
    name = models.CharField(max_length=50)
    author = models.CharField(max_length=30)
    price = models.FloatField()

    def __str__(self):
        return self.name


class Task(models.Model):
    title = models.CharField(max_length=25)
    description = models.TextField()
    owner = models.ForeignKey(User, on_delete=models.CASCADE)