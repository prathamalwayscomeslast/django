from django.db import models

# Create your models here.
class Patient(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    disease = models.CharField(max_length=100)
    doctor = models.CharField(max_length=100)

    def _str_(self):
        return self.name
    