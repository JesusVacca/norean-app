from apps.members.models import Role
from django import forms
from apps.common.utils.custom_forms import BaseModelForm
from django.core.exceptions import ValidationError


class RoleForm(BaseModelForm):
    class Meta:
        model = Role
        fields = '__all__'
        labels = {
            'name':'Nombre del grupo',
            'permissions':'Permisos del sistema',
            'description':'Descripcion del grupo'
        }
        widgets = {
            'name':forms.TextInput(attrs={'placeholder':'Nombre del grupo'}),
            'description':forms.TextInput(attrs={'placeholder':'Descripcion del rol'})
        }


    def clean_name(self):
        name = self.cleaned_data['name'].capitalize()
        qs = Role.objects.filter(name=name)
        if self.instance and self.instance.pk:
            qs = qs.exclude(pk=self.instance.pk)
        if qs.exists():
            raise ValidationError('Este grupo ya existe en la base de datos')
        return name

    def save(self, commit=True):
        role = super().save(commit=False)
        role.name = self.cleaned_data['name'].capitalize()
        if commit:
            role.save()
            self.save_m2m()
        return role
