from apps.common.utils import InventoryStatus
from django.contrib.contenttypes.fields import GenericRelation
from django.db import models

class BaseInventoryItem(models.Model):
    location = models.ForeignKey(
        'classrooms.ClassRoom',
        on_delete=models.CASCADE,
        related_name='%(class)s_location',
    )
    category = models.ForeignKey(
        'inventory.InventoryItem',
        on_delete=models.CASCADE,
        related_name='%(class)s_category',
    )
    status = models.CharField(
        max_length=20,
        choices=InventoryStatus.choices,
        default=InventoryStatus.GOOD
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_by = models.ForeignKey('members.Member', on_delete=models.CASCADE)
    sku = models.CharField(max_length=100, unique=True, db_index=True, blank=True, null=True)
    observations = models.TextField(blank=True, null=True)
    reports = GenericRelation(
        'reports.Report',
        related_query_name='%(class)s_report',
    )

    class Meta:
        abstract = True
        ordering = ['-created_at']