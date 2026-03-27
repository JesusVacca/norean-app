from .models import AppConfig


def global_settings(request):
    try:
        config = AppConfig.objects.first()
    except AppConfig.DoesNotExist:
        config = None
    return {
        "site_name": config.site_name if config else "Mi App Web",
        "site_logo": config.site_logo.url if config and config.site_logo else None,
        "site_description": config.site_description if config and config.site_description else 'Panel de administración',
        "maintenance_mode": config.maintenance_mode if config else False,
        "items_per_page": config.items_per_page if config else 20,
        "cover__image": config.cover_image.url if config and config.cover_image else None,
    }