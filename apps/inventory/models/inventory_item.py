from django.db import models

class InventoryItem(models.Model):
    ITEM_TYPE_CHOICES = (
        ("Mobiliario", "Mobiliario"),
        ("Electrónico", "Electrónico"),
    )
    name = models.CharField(max_length=100, unique=True, db_index=True)
    item_type = models.CharField(max_length=100, choices=ITEM_TYPE_CHOICES,)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f'{self.name.upper()} - {str(self.item_type)}'

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Categoría de inventario'
        verbose_name_plural = 'Categorias de Inventario'