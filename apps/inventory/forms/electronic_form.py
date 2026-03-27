from django import forms
from apps.classrooms.models import ClassRoom
from apps.common.utils import BaseModelForm
from apps.inventory.models import ElectronicDevice, InventoryItem


class ElectronicForm(BaseModelForm):

    quantity = forms.IntegerField(
        widget=forms.NumberInput(attrs={'class':'form__input', 'placeholder':'Número de elementos a crear'}),
        required=False,
    )

    class Meta:
        model = ElectronicDevice
        fields = ['category','location','observations','status','brand','power_supply','specifications']

    def __init__(self, *args, **kwargs):
        self.request = kwargs.pop('request', None)
        user = getattr(self.request, 'user', None)
        super().__init__(*args, **kwargs)
        self.fields['category'].queryset = InventoryItem.objects.filter(
            item_type__contains='Electrónico',
        )
        if user:
            profile = getattr(user, 'teacher_profile', None)
            self.fields['location'].queryset = ClassRoom.objects.filter(head_teacher=profile) if profile else ClassRoom.objects.all()
