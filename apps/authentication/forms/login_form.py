from django import forms
from django.contrib.auth import authenticate
from django.core.exceptions import ValidationError


class LoginForm(forms.Form):
    username = forms.CharField(
        label='Correo electrónico',
        widget=forms.EmailInput(attrs={'class': 'form__input','placeholder': 'tu.correo@ejemplo.com'}),
    )
    password = forms.CharField(
        label='Contraseña',
        widget=forms.PasswordInput(attrs={'class': 'form__input','placeholder': '●●●●●●●●●'}),
    )


    def clean(self):
        username = self.cleaned_data.get('username')
        password = self.cleaned_data.get('password')
        auth_member = authenticate(email=username, password=password)
        if not auth_member:
            raise ValidationError('Usuario y/o contraseña incorrecta')
        if not auth_member.is_active:
            raise ValidationError('No es posible iniciar sesión, esta cuenta esta suspendida')
        self.cleaned_data['auth_member'] = auth_member
        return self.cleaned_data

