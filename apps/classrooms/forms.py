from apps.classrooms.models import ClassRoom
from apps.common.utils import BaseModelForm


class ClassRoomForm(BaseModelForm):
    class Meta:
        model = ClassRoom
        fields = ['name','label','head_teacher','is_active','quantity_student']
    def clean_head_teacher(self):
        head_teacher = self.cleaned_data['head_teacher']
        if head_teacher:
            qs = ClassRoom.objects.filter(head_teacher=head_teacher)
            if self.instance and self.instance.pk:
                qs = qs.exclude(pk=self.instance.pk)
            if qs.exists():
                self.add_error('head_teacher',f'Este docente, ya tiene un aula ({qs.first().name}) asignado. Por favor intente con otro disponible')
        return head_teacher

    def clean_name(self):
        return self.cleaned_data['name'].upper()

    def clean_label(self):
        return self.cleaned_data['label'].upper() if self.cleaned_data['label'] else ''
