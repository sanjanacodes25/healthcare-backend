from django.contrib import admin
from .models import Patient, Doctor, PatientDoctorMapping


@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ['name', 'age', 'gender', 'blood_group', 'created_by', 'created_at']
    list_filter = ['gender', 'blood_group']
    search_fields = ['name', 'email', 'phone']


@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ['name', 'specialization', 'email', 'experience_years', 'hospital']
    list_filter = ['specialization']
    search_fields = ['name', 'email', 'specialization']


@admin.register(PatientDoctorMapping)
class MappingAdmin(admin.ModelAdmin):
    list_display = ['patient', 'doctor', 'assigned_at']
    list_filter = ['assigned_at']