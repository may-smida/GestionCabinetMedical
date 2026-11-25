from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.exceptions import ValidationError
from django.core.validators import MinLengthValidator, RegexValidator
from django.db import models
# Create your models here.
class User(AbstractUser):
    pass
class speciality(models.Model):
    name = models.CharField(max_length=50)
    description = models.TextField()

    def __str__(self):
        return self.name

class doctor(models.Model):
    license_number = models.CharField(max_length=6, unique=True)
    phone_number = models.CharField(max_length=10)

class patient(models.Model):
    phone_number = models.CharField(max_length=50)
    birth_date = models.DateField()
    phone_number = models.CharField(max_length=10)
