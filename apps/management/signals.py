from django.db.models.signals import post_migrate
from django.dispatch import receiver

from apps.management.models import AppConfig


@receiver(post_migrate)
def create_default_app_config(sender, **kwargs):
    if sender.name == 'apps.management':
        try:
            AppConfig.objects.create(
                id=1,
                site_name='My App',
                site_description='My panel',
                items_per_page=10
            )
        except Exception as e:
            print('Paso algo {}'.format(e))