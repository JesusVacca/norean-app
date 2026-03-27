from django.db import models
from .base_inventory_item import BaseInventoryItem

class ElectronicDevice(BaseInventoryItem):
    brand = models.CharField(max_length=100)
    specifications = models.TextField(blank=True, null=True)
    power_supply = models.CharField(max_length=50, blank=True, null=True)

    def is_notes(self):
        return bool(self.observations)

    @property
    def model_key(self):
        return 'electronic_device'

    def __str__(self):
        return f"{self.category} - {self.pk}"

    class Meta:
        verbose_name = 'Aparato electronico'
        verbose_name_plural = 'Aparatos electronicos'
