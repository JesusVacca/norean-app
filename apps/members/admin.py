from django.contrib import admin
from apps.members.models import Member, StudentProfile, TeacherProfile, Role, AppPermission
# Register your models here.

admin.site.register(Member)
admin.site.register(StudentProfile)
admin.site.register(TeacherProfile)
admin.site.register(Role)
admin.site.register(AppPermission)
