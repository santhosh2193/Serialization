from django.db import models

# Create your models here.
class Employee(models.Model):
    Name = models.CharField(max_length=30)
    Role = models.CharField(max_length=30)
    Phn_Num = models.CharField(max_length=30)
    Location = models.CharField(max_length=40)
