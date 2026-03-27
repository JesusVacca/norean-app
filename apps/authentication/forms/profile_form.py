from django import forms
from apps.common.utils import BaseModelForm
from apps.members.models import Member


class ProfileForm(BaseModelForm):
    custom_password = forms.CharField(
        label="Contraseña",
        widget=forms.PasswordInput(attrs={"placeholder": "Ingrese una contraseña"}),
        required=False,
    )
    class Meta:
        model = Member
        fields = ['first_name', 'last_name','phone',]
        labels = {
            'first_name': 'Nombres',
            'last_name': 'Apellidos',
            'phone': 'Número de telefono',
        }

    def save(self, commit=True):
        instance = super().save(commit=False)
        password = self.cleaned_data['custom_password']
        if password:
            instance.set_password(password)
        if commit:
            instance.save()
        return instance