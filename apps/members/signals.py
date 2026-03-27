import os
from dotenv import load_dotenv
from django.db.models.signals import post_migrate, post_save
from django.dispatch import receiver
from django.db.utils import ProgrammingError, OperationalError

from apps.members.models import Member, StudentProfile, TeacherProfile, Role, AppPermission, PemissionForModel
from apps.common.utils import BaseRole, PERMISSION_MAPPING


load_dotenv()

DATA_SUPERUSER = {
    "first_name": os.getenv("FIRST_NAME"),
    "last_name": os.getenv("LAST_NAME"),
    "email": os.getenv("EMAIL"),
    "phone": os.getenv("PHONE"),
    "document_type": os.getenv("DOCUMENT_TYPE"),
    "document_number": os.getenv("DOCUMENT_NUMBER"),
    "is_main": True,
    "password": os.getenv("PASSWORD"),
}


@receiver(post_migrate)
def create_default_role(sender, **kwargs):
    if sender.name != "apps.members":
        return
    try:
        for _, value in BaseRole.choices:
            Role.objects.get_or_create(name=value)
    except (ProgrammingError, OperationalError):
        # La tabla todavía no existe
        pass


@receiver(post_migrate)
def default_superuser_role(sender, **kwargs):
    if sender.name != "apps.members":
        return
    try:
        data_copy = DATA_SUPERUSER.copy()
        email = data_copy.pop("email")
        password = data_copy.pop("password")
        document_number = data_copy.pop("document_number")

        if not Member.objects.filter(email=email, document_number=document_number).exists():
            Member.objects.create_superuser(
                email=email,
                password=password,
                document_number=document_number,
                **data_copy,
            )
    except (ProgrammingError, OperationalError):
        pass


@receiver(post_migrate)
def default_app_permission(sender, **kwargs):
    if sender.name != "apps.members":
        return
    try:
        for model_name, permissions in PERMISSION_MAPPING.items():
            model, _ = PemissionForModel.objects.get_or_create(name=model_name)
            for code_name, description in permissions.items():
                AppPermission.objects.get_or_create(
                    code=code_name,
                    defaults={"description": description, "model": model},
                )
    except (ProgrammingError, OperationalError):
        pass


@receiver(post_save, sender=Member)
def build_default_profile(sender, instance, created, **kwargs):
    if not created:
        return

    if instance.role.name == BaseRole.TEACHER and not hasattr(instance, "teacher_profile"):
        TeacherProfile.objects.create(member=instance)

    elif instance.role.name == BaseRole.STUDENT and not hasattr(instance, "student_profile"):
        StudentProfile.objects.create(member=instance)

    is_superuser = instance.role.name == BaseRole.SUPER_ADMIN
    is_staff = is_superuser
    Member.objects.filter(pk=instance.pk).update(is_superuser=is_superuser, is_staff=is_staff)
