from django import forms

from apps.inventory.models import Furniture
from apps.members.models import StudentProfile
from apps.common.utils import BaseModelForm, BaseRole


class AssignamentFurnitureForm(BaseModelForm):
    class Meta:
        model = Furniture
        fields = ['status','assigned_to','observations']
        labels = {
            'status': 'Estado del elemento',
            'observations': 'Observaciones',
            'assigned_to': 'Encargado del elemento',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        class_room = getattr(self.instance, "location", None)
        if class_room and class_room.id:
            # Estudiantes ya asignados a pupitres en esta aula
            occupied_students = StudentProfile.objects.filter(
                furniture__location=class_room
            ).distinct()
            # Si estás editando, permitir los que ya están en este pupitre
            if self.instance.pk:
                occupied_students = occupied_students.exclude(
                    furniture=self.instance
                )
                self.fields["assigned_to"].queryset = StudentProfile.objects.filter(
                classroom_id=class_room.id
                ).exclude(
                    id__in=occupied_students.values_list("id", flat=True)
                )
        else:
            self.fields["assigned_to"].queryset = StudentProfile.objects.none()

