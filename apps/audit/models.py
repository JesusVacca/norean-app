from django.db import models
from apps.common.utils import AuditAction


class AuditLog(models.Model):
    memeber = models.ForeignKey(
        "members.Member",
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="audit_logs",
    )

    action = models.CharField(
        max_length=20,
        choices=AuditAction.choices,
        default=AuditAction.CREATE
    )

    entity = models.CharField(
        max_length=100,
        blank=True,
        null=True
    )

    entity_id = models.CharField(
        max_length=50,
        blank=True,
        null=True
    )

    description = models.TextField(
        blank=True,
        null=True,
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Log de auditoría"
        verbose_name_plural = "Logs de auditoría"

