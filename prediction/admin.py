from django.contrib import admin
from .models import Patient, PredictionResult

@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'age', 'gender', 'email', 'created_at')
    search_fields = ('first_name', 'last_name', 'email')
    list_filter = ('gender', 'created_at')
    ordering = ('-created_at',)

@admin.register(PredictionResult)
class PredictionResultAdmin(admin.ModelAdmin):
    list_display = ('patient', 'prediction', 'prediction_probability', 'created_at')
    list_filter = ('prediction', 'created_at')
    search_fields = ('patient__first_name', 'patient__last_name')
    ordering = ('-created_at',)
