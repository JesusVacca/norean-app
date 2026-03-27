from django import forms
from apps.common.utils import BaseModelForm, BaseRole
from apps.members.models import Member, Role


class MemberForm(BaseModelForm):

    custom_password = forms.CharField(
        label='Contraseña',
        widget=forms.PasswordInput(attrs={'placeholder': '🗝️ Contraseña del usuario'}),
        required=False
    )


    class Meta:
        model = Member
        fields = [
            'first_name',
            'last_name',
            'email',
            'phone',
            'document_type',
            'document_number',
            'role',
        ]
        labels = {
            'first_name': 'Nombres',
            'last_name': 'Apellidos',
            'email': 'Correo electrónico',
            'phone':'Número de telefono',
            'document_type':'Tipo de documento',
            'document_number':'Número de documento',
        }
        widgets = {
            'first_name': forms.TextInput(attrs={'placeholder': 'Nombres del usuario'}),
            'last_name': forms.TextInput(attrs={'placeholder': 'Apellidos del usuario'}),
            'email': forms.EmailInput(attrs={'placeholder': '💌 correo@ejemplo.com'}),
            'phone': forms.NumberInput(attrs={'placeholder': 'Número de telefono. Ejemplo 3117984621'}),
            'document_number': forms.NumberInput(attrs={'placeholder': 'Número de documento.'}),
        }

    def save(self, commit=True):
        instance = super().save(commit=False)
        password = self.cleaned_data['custom_password']
        if password:
            instance.set_password(password)
        if commit:
            instance.save()
        return instance

    def __load_role(self, user):
        roles = Role.objects.all()
        if user:
            if user.is_superuser or user.has_perm('crear_super_usuarios'):
                return roles
            if user.role:
                if user.role.name == BaseRole.ADMIN:
                    return roles.exclude(name=BaseRole.SUPER_ADMIN)
                if user.role.name == BaseRole.TEACHER:
                    return roles.filter(name=BaseRole.STUDENT)
        return Role.objects.none()

    def __init__(self, *args, **kwargs):
        self.request = kwargs.pop('request', None)
        user = getattr(self.request, 'user', None)
        super().__init__(*args, **kwargs)


        self.fields['role'].queryset = self.__load_role(user)

        if user and self.instance and user.pk == self.instance.pk:
            self.fields['role'].disabled = True

        if not self.instance or not self.instance.pk:
            self.fields['custom_password'].required = True





