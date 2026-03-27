import os.path

from django.db import models

# Create your models here.

class AppConfig(models.Model):
    site_name = models.CharField(max_length=20)
    site_description = models.CharField(max_length=30)
    site_logo = models.ImageField(upload_to="config/", blank=True, null=True)
    cover_image = models.ImageField(upload_to="config/", blank=True, null=True)
    maintenance_mode = models.BooleanField(choices=[(True,'Si'),(False,'No')],default=False)
    items_per_page = models.IntegerField(default=10)

    def __str__(self):
        return self.site_name

    def _deleted_image(self, image):
        if os.path.isfile(image.path):
            os.remove(image.path)
            print('Old image deleted')

    def save(self, *args, **kwargs):
        self.pk = 1
        if self.pk and type(self).objects.filter(pk=self.pk).exists():
            old_app_config = type(self).objects.get(pk=self.pk)
            old_image = old_app_config.site_logo
            if self.site_logo and old_image and old_image.url != self.site_logo.url:
                self._deleted_image(old_image)
        super().save(*args, **kwargs)

    class Meta:
        verbose_name = "Configuracion de la aplicacion"
        verbose_name_plural = "Configuraciones de la aplicacion"
