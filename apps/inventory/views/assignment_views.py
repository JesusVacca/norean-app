from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import TemplateView, UpdateView

from apps.common.utils import BaseRole
from apps.inventory.models import Furniture
from apps.inventory.forms import AssignamentFurnitureForm
from apps.classrooms.models import ClassRoom


class AssignmentListView(LoginRequiredMixin, TemplateView):
    template_name = 'inventory/assignment-list.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        is_teacher = self.request.user.role.name == BaseRole.TEACHER
        selected_classroom = self.request.GET.get('selected_classroom')
        try:
            selected_classroom = int(selected_classroom)
        except (TypeError, ValueError):
            selected_classroom = 0
        classrooms = (
            ClassRoom.objects.all()
            if not is_teacher
            else
            ClassRoom
            .objects
            .prefetch_related('furniture_location')
            .filter(head_teacher=self.request.user.teacher_profile)
        )
        context['classrooms'] = classrooms
        context['selected_classroom'] = selected_classroom
        context['is_teacher'] = is_teacher
        context['current_classroom'] = (
            classrooms.filter(pk=selected_classroom).first()
            if not is_teacher
            else
            classrooms.first()
        )
        return context


class AssignamentUpdateView(LoginRequiredMixin, UpdateView):
    template_name = 'inventory/assignment-update.html'
    model = Furniture
    form_class = AssignamentFurnitureForm
    success_url = reverse_lazy('management:inventory:assignments')
