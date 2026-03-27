from django.contrib import admin
from apps.inventory.models import Furniture, ElectronicDevice
# Register your models here.

admin.site.register(Furniture)
admin.site.register(ElectronicDevice)

