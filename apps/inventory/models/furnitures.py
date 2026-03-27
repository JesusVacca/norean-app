from django.db import models
from .base_inventory_item import BaseInventoryItem

class Furniture(BaseInventoryItem):
    assigned_to = models.ManyToManyField(
        'members.StudentProfile',
        blank=True,
        related_name='furniture'
    )
    @property
    def model_key(self):
        return 'furniture'

    def __str__(self):
        return f'{self.category} {self.id}'
    class Meta:
        verbose_name = 'Mobiliario'
        verbose_name_plural = 'Mobiliarios'
