from django.db import models



class PemissionForModel(models.Model):
    name = models.CharField(max_length=120, unique=True, db_index=True)
    def __str__(self):
        return self.name


class AppPermission(models.Model):
    code = models.CharField(max_length=120, unique=True, db_index=True)
    description = models.CharField(max_length=120, blank=True, null=True)
    model = models.ForeignKey(PemissionForModel, on_delete=models.PROTECT, editable=False)

    def __str__(self):
        return self.description or self.code


class Role(models.Model):
    name = models.CharField(max_length=100, unique=True, db_index=True)
    permissions = models.ManyToManyField(AppPermission, blank=True)
    description = models.CharField(max_length=120, blank=True, null=True)


    class Meta:
        ordering = ['name']
        verbose_name = 'rol'
        verbose_name_plural = 'roles'

    def __str__(self):
        return self.name