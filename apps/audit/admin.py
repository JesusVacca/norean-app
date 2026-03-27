from django.contrib import admin
from apps.audit.models import AuditLog
# Register your models here.
admin.site.register(AuditLog)
