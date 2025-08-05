from django.db import models

from dataclasses import dataclass
# Create your models here.

class places(models.Model):
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='picture')
    desc = models.TextField()
    price = models.IntegerField()
    offer = models.BooleanField(default=False)

class Latest_Place(models.Model):
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='picture')
    date = models.DateField()
    Caption = models.TextField()
    Desc = models.TextField()


