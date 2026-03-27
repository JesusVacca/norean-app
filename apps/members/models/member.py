from django.db import models
from django.contrib.auth.models import BaseUserManager, AbstractBaseUser
from apps.common.utils.choices import BaseRole, DocumentType, InventoryStatus

class BaseManager(BaseUserManager):
    def create_user(self, email, password, **extra_fields):
        email = self.normalize_email(email)
        member = self.model(email=email, **extra_fields)
        member.set_password(password)
        member.save(using=self._db)
        return member
    def create_superuser(self, email, password, **extra_fields):
        from apps.members.models import Role
        superadmin_role, _ = Role.objects.get_or_create(name=BaseRole.SUPER_ADMIN)
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('is_active', True)
        extra_fields.setdefault('role', superadmin_role)
        return  self.create_user(email, password, **extra_fields)

class Member(AbstractBaseUser):
    is_staff = models.BooleanField(default=False)
    is_superuser = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True, choices=((True, 'Activo'), (False, 'Inactivo')))
    is_main = models.BooleanField(default=False, editable=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_by = models.ForeignKey('self', on_delete=models.SET_NULL, null=True, blank=True)

    first_name = models.CharField(max_length=255)
    last_name = models.CharField(max_length=255, null=True, blank=True)
    email = models.EmailField(unique=True, db_index=True)
    phone = models.CharField(max_length=10, null=True, blank=True)
    document_type = models.CharField(max_length=5,choices=DocumentType.choices, default=DocumentType.CC)
    document_number = models.CharField(max_length=30, unique=True, db_index=True)
    role = models.ForeignKey(
        'members.Role',
        on_delete=models.PROTECT,
        related_name='members',
    )
    objects = BaseManager()
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['first_name', 'document_number']
    EMAIL_FIELD = 'email'

    @property
    def is_teacher(self):
        return bool(self.role.name == BaseRole.TEACHER)

    @property
    def is_student(self):
        return bool(self.role.name == BaseRole.STUDENT)

    def has_perm(self, perm, obj=None):
        return True if self.is_superuser else self.role.permissions.filter(code=perm).exists()

    def has_perms(self, perms, obj=None):
        return all( self.has_perm(perm, obj) for perm in perms )

    def has_module_perms(self, app_label):
        return True

    def full_name(self):
        return '%s %s' % (self.first_name, self.last_name if self.last_name else "")

    @property
    def is_debt_free(self):
        if self.is_student:
            profile = getattr(self, 'student_profile', None)
            if profile:
                # Si tiene algún furniture que NO esté en GOOD → tiene deuda
                has_bad_furniture = profile.furniture.exclude(
                    status=InventoryStatus.GOOD
                ).exists()

                return not has_bad_furniture

        elif self.is_teacher:
            profile = getattr(self, 'teacher_profile', None)
            if profile:
                classroom = getattr(profile, 'classroom_head_teacher', None)
                if classroom:
                    # Si existe algún estudiante con furniture en mal estado
                    has_bad_furniture = classroom.student_profile.filter(
                        furniture__isnull=False
                    ).exclude(
                        furniture__status=InventoryStatus.GOOD
                    ).exists()

                    return not has_bad_furniture
        return True

    class Meta:
        ordering = ('-created_at',)
        verbose_name = 'Usuario'
        verbose_name_plural = 'Usuarios'
