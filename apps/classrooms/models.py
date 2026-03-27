from django.db import models

# Create your models here.

class ClassRoom(models.Model):
    name = models.CharField(max_length=100, db_index=True)
    label = models.CharField(max_length=5, blank=True, null=True)
    head_teacher = models.OneToOneField(
        'members.TeacherProfile',
        on_delete=models.SET_NULL,
        related_name='classroom_head_teacher',
        null=True,
        blank=True
    )
    quantity_student = models.PositiveIntegerField(default=10)
    is_active = models.BooleanField(default=True, choices=((True, 'Activa'), (False, 'Inactiva')))
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_by = models.ForeignKey('members.Member',on_delete=models.SET_NULL, null=True, blank=True)

    @property
    def diference_furniture(self):
        return self.quantity_student - self.furniture_location.count()

    def __str__(self):
        return f'{self.name} {self.label.upper() if self.label else ""}, Director {self.head_teacher if self.head_teacher else "- sin asignar"}'

    class Meta:
        ordering = ('-name',)
        verbose_name = 'Aula de clase'
        verbose_name_plural = 'Aulas de clases'
        constraints = [
            models.UniqueConstraint(
                fields=('name', 'head_teacher','label'),
                name='unique_classroom_name_teacher_label'
            )
        ]