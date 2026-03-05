from django.db import models
from django.urls import reverse


class Services(models.Model):
    nom = models.CharField(max_length=100)
    description = models.TextField()
    prix = models.DecimalField(max_digits=10, decimal_places=2)


    def __str__(self):
      self.nom