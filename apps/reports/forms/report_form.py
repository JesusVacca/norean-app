from datetime import date, datetime, time
from django import forms
from apps.common.utils import BaseModelForm
from apps.inventory.models import Furniture, ElectronicDevice
from apps.reports.models import Report
from apps.classrooms.models import ClassRoom


class ReportForm(BaseModelForm):
    class Meta:
        model = Report
        fields = ['title','status','assigned_to','resolved_at','description']
        widgets = {
            'resolved_at': forms.DateTimeInput(
                attrs={'type': 'datetime-local'},
                format='%Y-%m-%dT%H:%M'
            ),
        }

    def __init__(self, *args, **kwargs):
        element = kwargs.pop('element', None)
        request = kwargs.pop('request', None)

        user = getattr(request, 'user', None)
        super().__init__(*args, **kwargs)

        if self.instance and self.instance.pk:
            element = getattr(self.instance, 'content_object', None)
            self.fields['resolved_at'].widget.attrs['readonly'] = True

        self.fields['resolved_at'].input_formats = ['%Y-%m-%dT%H:%M']

        if not user.is_superuser or not user.is_staff:
            self.fields['status'].widget.attrs['readonly'] = True

        min_value = datetime.combine(date.today(), time.min).strftime('%Y-%m-%dT%H:%M')
        self.fields['resolved_at'].widget.attrs['min'] = min_value

        if element and element.location:
            self.fields['assigned_to'].queryset = ClassRoom.objects.filter(pk=element.location.pk)
            self.initial['assigned_to'] = element.location.pk
            self.fields['assigned_to'].widget.attrs['disabled'] = True

