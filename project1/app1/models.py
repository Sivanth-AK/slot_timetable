from django.db import models

# Create your models here.
class Student(models.Model):
    regno=models.IntegerField(primary_key=True)
    name=models.CharField(max_length=30)
    dept=models.CharField(max_length=15)
    cgpa=models.FloatField()