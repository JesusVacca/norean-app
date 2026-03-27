from apps.common.utils.custom_forms import BaseModelForm
from apps.members.models import TeacherProfile
from django import forms


class TeacherProfileForm(BaseModelForm):
    class Meta:
        model = TeacherProfile
        fields = [
            'contract_type',
            'hire_date',
            'contract_end_date',
            'subject',
        ]
        labels = {
            'hire_date': 'Fecha de contratación',
            'subject': 'Especialidad del docente',
        }
        widgets = {
            'hire_date': forms.DateInput(attrs={'type': 'date'}),
            'contract_end_date': forms.DateInput(attrs={'type': 'date'}),
        }