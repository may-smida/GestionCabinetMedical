from django.db import models

# Create your models here.
class Status(models.TextChoices):
        PENDING = 'PENDING', 'En attente'
        CONFIRMED = 'CONFIRMED', 'Confirmé'
        CANCELLED = 'CANCELLED', 'Annulé'
        
class Appointment(models.Model):
    reason = models.TextField()
    duration_minutes = models.IntegerField(max_length=30)
    appointment_date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    date = models.DateField()
    time = models.TimeField()
    doctor = models.ForeignKey('AccountApp.doctor', on_delete=models.CASCADE)
    patient = models.ForeignKey('AccountApp.patient', on_delete=models.CASCADE)
