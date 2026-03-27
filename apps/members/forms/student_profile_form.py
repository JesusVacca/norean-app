from apps.common.utils.custom_forms import BaseModelForm
from apps.members.models import StudentProfile
from django import forms


class StudentProfileForm(BaseModelForm):
    class Meta:
        model = StudentProfile
        fields = '__all__'
        labels = {
            'member':'Estidiante',
            'grade':'Grado actual del estudiante',
            'guardian_name':'Nombre del acudinte',
            'classroom':'Aula'
        }
    def __init__(self, *args, **kwargs):
        self.request = kwargs.pop('request', None)
        user = getattr(self.request, 'user', None)
        super().__init__(*args, **kwargs)

        if user and not user.is_superuser:
            self.fields['classroom'].disabled = True
