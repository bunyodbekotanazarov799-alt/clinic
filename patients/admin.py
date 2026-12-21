from django.contrib import admin

from .models import Patient


@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ('id', 'full_name', 'age', 'diagnosis', 'doctor', 'visit_date')
    search_fields = ('full_name', 'diagnosis',)
    list_filter = ('doctor',)
