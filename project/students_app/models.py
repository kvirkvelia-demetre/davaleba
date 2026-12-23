from django.db import models

class Student(models.Model):
    first_name = models.CharField()
    last_name = models.CharField()
    email = models.EmailField()
    age = models.IntegerField()
    course = models.CharField()

    def __str__(self):
        return self.first_name
