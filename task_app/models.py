from django.db import models

# Create your models here.

class Student(models.Model):
   name = models.CharField(max_length=100)
   def __str__(self):
      return self.name

class Task(models.Model):
   stu = models.ForeignKey(
      to=Student,on_delete=models.CASCADE
   )
   kaj = models.CharField(max_length=100)
   def __str__(self):
      return self.kaj
