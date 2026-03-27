from apps.classrooms.models import ClassRoom
from apps.common.utils import BaseModelForm, BaseRole
from apps.inventory.models import Furniture, InventoryItem
from django import forms


class FurnitureForm(BaseModelForm):
    quantity = forms.IntegerField(
        min_value=1,
        required=False,
        label='Número de mobiliarios a crear',
        widget=forms.TextInput(attrs={'placeholder':'Ejemplo: 1, 2, 3, etc'})
    )
    class Meta:
        model = Furniture
        fields = ['category','location','observations','assigned_to','status',]

    def __init__(self, *args, **kwargs):
        self.request = kwargs.pop('request', None)
        user = getattr(self.request, 'user', None)
        super().__init__(*args, **kwargs)

        self.fields['assigned_to'].widget.attrs.update({
            'readonly': True,
            'style': 'pointer-events:none; background-color:#f5f5f5;'
        })

        if user and user.pk:
            teacher_profile = getattr(user,'teacher_profile',None)
            is_teacher = user.role.name == BaseRole.TEACHER
            if is_teacher and  teacher_profile:
                self.fields['location'].queryset = ClassRoom.objects.filter(head_teacher=teacher_profile)

        if self.instance and self.instance.pk:
            self.fields.pop('quantity')
        self.fields['category'].queryset = InventoryItem.objects.filter(
            item_type__contains='Mobiliario',
        )