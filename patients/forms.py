from django import forms

from .models import Patient


class PatientForm(forms.ModelForm):
    class Meta:
        model = Patient
        fields = ['full_name', 'age', 'diagnosis', 'doctor', 'visit_date']
        widgets = {
            'full_name': forms.TextInput(attrs={'placeholder': 'F.I.Sh'}),
            'diagnosis': forms.TextInput(attrs={'placeholder': 'Tashxis'}),
            'visit_date': forms.DateInput(format='%Y-%m-%d', attrs={'type': 'date'}),
        }
