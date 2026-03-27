from django import forms

from apps.common.utils.custom_forms import BaseModelForm
from apps.management.models import AppConfig


class AppConfigForm(BaseModelForm):
    class Meta:
        model = AppConfig
        fields = ['site_name','site_description','items_per_page','maintenance_mode']

