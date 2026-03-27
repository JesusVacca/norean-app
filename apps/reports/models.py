from django.utils import timezone
from django.db import models
from django.contrib.contenttypes.models import ContentType
from django.contrib.contenttypes.fields import GenericForeignKey

from apps.common.utils import ReportStatus
# Create your models here.

class Report(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    resolved_at = models.DateTimeField()
    status = models.CharField(
        choices=ReportStatus.choices,
        default=ReportStatus.PENDING,
        max_length=15,
    )
    content_type = models.ForeignKey(ContentType, on_delete=models.CASCADE)
    object_id = models.PositiveIntegerField()
    content_object = GenericForeignKey("content_type", "object_id")
    reported_by = models.ForeignKey(
        'members.Member',
        related_name='reports_created',
        on_delete=models.CASCADE,
    )
    assigned_to = models.ForeignKey(
        'classrooms.ClassRoom',
        related_name='reports_assigned',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
    )

    notes = models.JSONField(default=list, blank=True, editable=False)

    def add_notes(self, author, message):
        if not self.pk:
            return
        notes = {
            'author': author,
            'message': message,
            'created_at': timezone.localtime().strftime("%d/%m/%y %H:%M"),
        }
        if not self.notes:
            self.notes = []
        if len(self.notes) > 5:
            return
        self.notes.append(notes)
        self.save(update_fields=['notes'])


    @property
    def is_deadline_passed(self):
        return bool(self.resolved_at and timezone.now() > self.resolved_at)


    def mark_as_resolved(self):
        self.status = ReportStatus.RESOLVED
        self.resolved_at = timezone.now()
        self.save()

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Reporte'
        verbose_name_plural = 'Reportes'

