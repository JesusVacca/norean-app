from django.db import models
from apps.common.utils.choices import ContractType, SubjectChoices


class StudentProfile(models.Model):
    member =  models.OneToOneField(
        'members.Member',
        related_name='student_profile',
        on_delete=models.CASCADE
    )
    grade = models.CharField(max_length=15, null=True, blank=True)
    guardian_name = models.CharField(max_length=100, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    classroom = models.ForeignKey('classrooms.ClassRoom', on_delete=models.SET_NULL, null=True, blank=True, related_name='student_profile')

    def __str__(self):
        return f'{self.member.first_name} {self.member.last_name if self.member.last_name else ""}'

    def save(self, *args, **kwargs):
        if self.classroom and not self.grade:
            self.grade = self.classroom.name
        super().save(*args, **kwargs)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Perfil de estudiante'
        verbose_name_plural = 'Perfiles de estudiantes'

class TeacherProfile(models.Model):
    member =  models.OneToOneField(
        'members.Member',
        related_name='teacher_profile',
        on_delete=models.CASCADE
    )
    contract_type = models.CharField(
        max_length=2,
        choices=ContractType.choices,
        default=ContractType.FULL_TIME,
        verbose_name="Tipo de contrato"
    )
    contract_end_date = models.DateField(
        blank=True,
        null=True,
        verbose_name="Fecha de finalización del contrato"
    )
    subject = models.CharField(max_length=40, choices=SubjectChoices.choices, default=SubjectChoices.OTHER)
    hire_date = models.DateField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f'{self.member.first_name} {self.member.last_name if self.member.last_name else ""}'

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Perfil de docente'
        verbose_name_plural = 'Perfiles de docentes'
