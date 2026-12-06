from django.contrib import admin

from AccountApp.models import *
from AppointmentApp.admin import AppointmentInline

# Register your models here.
@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ('username', 'phone', 'licence_number')
    ordering = ('username',)
    search_fields = ('username',)
    list_filter = ('licence_number',)

@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ('username', 'national_id', 'phone', 'birth_date')
    inlines = [AppointmentInline]

@admin.register(Speciality)
class SpecialityAdmin(admin.ModelAdmin):
    pass