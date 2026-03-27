from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import ListView, UpdateView

from apps.members.models import StudentProfile, TeacherProfile
from apps.members.forms import TeacherProfileForm, StudentProfileForm
from apps.common.utils import BaseRole
from apps.management.models import AppConfig


class StudentProfileView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    template_name = 'members/student-profile-list.html'
    model = StudentProfile
    context_object_name = 'student_profiles'
    permission_required = 'listar_perfil_estudiante'

    def get_paginate_by(self, queryset):
        app_config = AppConfig.objects.first()
        return app_config.items_per_page if app_config else 10


    def get_queryset(self):
        queryset = StudentProfile.objects.filter(member__role__name=BaseRole.STUDENT)
        is_teacher = self.request.user.role.name == BaseRole.TEACHER
        if is_teacher:
            try:
                queryset = queryset.filter(
                    classroom__head_teacher=self.request.user.teacher_profile,
                )
            except Exception as e:
                pass
        return queryset



class StudentProfileUpdateView(LoginRequiredMixin,UpdateView):
    template_name = 'members/profile-update.html'
    model = StudentProfile
    success_url = reverse_lazy('management:members:student-profile')
    form_class = StudentProfileForm

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['form_title'] = 'Perfil de estudiante'
        context['go_back'] = reverse_lazy('management:members:student-profile')
        return context

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['request'] = self.request
        return kwargs




class TeacherProfileView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    template_name = 'members/teacher-profile-list.html'
    model = TeacherProfile
    context_object_name = 'teacher_profiles'
    permission_required = 'listar_perfil_docente'

class TeacherProfileUpdateView(LoginRequiredMixin, UpdateView):
    model = TeacherProfile
    template_name = 'members/profile-update.html'
    success_url = reverse_lazy('management:members:teacher-profile')
    form_class = TeacherProfileForm
