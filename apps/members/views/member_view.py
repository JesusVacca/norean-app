from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.db.models import Q
from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, View

from apps.members.models import Member, StudentProfile, Role
from apps.members.forms import MemberForm
from apps.common.utils import Notify, BaseRole
from apps.management.models import AppConfig
from apps.classrooms.models import ClassRoom

class MemberListView(LoginRequiredMixin,PermissionRequiredMixin, ListView):
    model = Member
    context_object_name = 'members'
    template_name = 'members/member-list.html'
    permission_required = 'listar_usuario'
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['selected_role'] = self.request.GET.get('selected_role','')
        context['search'] = self.request.GET.get('search','')
        context['groups'] = Role.objects.all().order_by('name')
        return context

    def _filter_teacher_students(self, queryset):
        current_member = self.request.user
        teacher_profile = current_member.teacher_profile
        if teacher_profile:
            student_ids_subquery = StudentProfile.objects.filter(
                classroom__head_teacher=teacher_profile
            ).values('member_id')
            return queryset.filter(id__in=student_ids_subquery)
        return queryset.none()

    def get_queryset(self):
        queryset = Member.objects.all()
        current_member = self.request.user
        filters = Q()
        selected_role = self.request.GET.get('selected_role','')
        search = self.request.GET.get('search','')
        if current_member.is_teacher:
            teacher_profile = getattr(current_member, 'teacher_profile', None)
            queryset = queryset.exclude(role__name__in=[BaseRole.TEACHER, BaseRole.ADMIN,BaseRole.SUPER_ADMIN])
            if teacher_profile:
                queryset = queryset.filter(student_profile__classroom__head_teacher=teacher_profile)
        if selected_role:
            filters &= Q(role__name=selected_role)
        if search:
            filters &= Q(first_name__icontains=search) | Q(email__icontains=search) | Q(document_number__contains=search)
        return queryset.filter(filters)

    def get_paginate_by(self, queryset):
        app_config = AppConfig.objects.first()
        return app_config.items_per_page if app_config else 10


class MemberCreateView(LoginRequiredMixin,PermissionRequiredMixin, CreateView):
    model = Member
    success_url = reverse_lazy('management:members:member-list')
    template_name = 'members/create.html'
    form_class = MemberForm
    permission_required = 'crear_usuario'

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['request'] = self.request
        return kwargs


    def form_valid(self, form):
        form.instance.created_by = self.request.user
        Notify.notify(self.request, 'Usuario creado con exito',)
        return super().form_valid(form)


class MemberUpdateView(LoginRequiredMixin, UpdateView):
    model = Member
    form_class = MemberForm
    success_url = reverse_lazy('management:members:member-list')
    template_name = 'members/create.html'
    slug_field = 'email'
    slug_url_kwarg = 'email'

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['request'] = self.request
        return kwargs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['is_updated'] = True
        context['form_title'] = 'Actualizar miembro del sistema'
        return context

class MemberDeleteView(LoginRequiredMixin, View):
    def post(self, request, *args, **kwargs):
        try:
            current_member = request.user
            member = Member.objects.get(email=kwargs['email'])
            if current_member != member:
                member.is_active = not member.is_active
                member.save()
                Notify.notify(request,f'Usuario {member.first_name} {'bloqueado' if not member.is_active else 'desbloqueado' } con exito', 'info' if not member.is_active else 'success')

            return redirect('management:members:member-list')
        except Member.DoesNotExist as e:
            print(e)