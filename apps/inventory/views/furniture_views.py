from django.db.models import Q
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.shortcuts import render, redirect
from django.urls import reverse_lazy, reverse
from django.views.generic import ListView, View, UpdateView, DeleteView, DetailView, CreateView

from apps.classrooms.models import ClassRoom
from apps.inventory.models import Furniture
from apps.inventory.forms import FurnitureForm
from apps.common.utils import QRCodeHelper, Notify, BaseRole, AuditAction, app_logs
from apps.management.models import AppConfig


class FurnitureListView(LoginRequiredMixin,PermissionRequiredMixin, ListView):
    model = Furniture
    context_object_name = 'furnitures'
    template_name = 'inventory/furniture-list.html'
    permission_required = 'listar_mueble'

    def get_paginate_by(self, queryset):
        app_config = AppConfig.objects.first()
        return app_config.items_per_page if app_config else 10

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        selected_classroom =  self.request.GET.get('selected_classroom')
        context['search'] = self.request.GET.get('search','')

        try:
            selected_classroom = int(selected_classroom)
        except (TypeError, ValueError):
            selected_classroom = 0

        context['selected_classroom'] = selected_classroom
        context['classrooms'] = ClassRoom.objects.all()
        return context

    def get_queryset(self):
        queryset = Furniture\
            .objects\
            .all()\
            .order_by('category__name')

        status = self.request.GET.get('status','')
        is_teacher = self.request.user.role.name == BaseRole.TEACHER
        search = self.request.GET.get('search','')
        selected_classroom = self.request.GET.get('selected_classroom','')
        filters = Q()
        if status:
            filters &= Q(status=status)
        if is_teacher:
            if self.request.user.teacher_profile:
                queryset = queryset.filter(
                    location__head_teacher=self.request.user.teacher_profile
                )
            else:
                queryset = queryset.none()
        if selected_classroom:
            filters &= Q(location_id=selected_classroom)
        if search:
            filters &= (
                    Q(category__name__icontains=search) |
                    Q(assigned_to__member__first_name__icontains=search) |
                    Q(assigned_to__member__last_name__icontains=search)
            )
        return queryset.filter(filters)


class FurnitureCreateView(LoginRequiredMixin,PermissionRequiredMixin, CreateView):
    template_name = 'inventory/furniture-create.html'
    form_class = FurnitureForm
    success_url = reverse_lazy('management:inventory:furnitures')
    permission_required = 'crear_mueble'

    def form_valid(self, form):
        form.instance.created_by = self.request.user
        quantity = int(self.request.POST.get('quantity') or 1)
        location = form.instance.location
        if quantity > location.diference_furniture:
            Notify.notify(self.request, 'No es posible crear más mobiliarios en este salón','error')
            return self.form_invalid(form)
        if quantity > 1:
            obj_list_furniture = [
                Furniture(
                    location=form.instance.location,
                    category=form.instance.category,
                    status=form.instance.status,
                    created_by=form.instance.created_by,
                    observations=form.instance.observations,
                )
                for _ in range(quantity - 1)
            ]
            Furniture.objects.bulk_create(obj_list_furniture)
        Notify.notify(
            self.request,
            'Se creó {} mobiliario'.format(quantity),
        )
        return super().form_valid(form)

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['request'] = self.request
        return kwargs



class FurnitureUpdateView(LoginRequiredMixin,PermissionRequiredMixin, UpdateView):
    model = Furniture
    template_name = 'inventory/furniture-create.html'
    form_class = FurnitureForm
    success_url = reverse_lazy('management:inventory:furnitures')
    slug_field = 'pk'
    slug_url_kwarg = 'pk'
    permission_required = 'editar_mueble'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['is_updated'] = True
        return context

    def form_valid(self, form):
        app_logs(action=AuditAction.UPDATE, member=self.request.user, entity='Furnitures(Mobiliarios)', entity_id=form.instance.id)
        return super().form_valid(form)


class FurnitureDetailView(DetailView):
    model = Furniture
    context_object_name = 'furniture'
    template_name = 'inventory/furniture-details.html'
    slug_field = 'pk'
    slug_url_kwarg = 'pk'

@login_required
def qr_furniture_view(request, pk):
    furniture = Furniture.objects.filter(pk=pk).first()
    absolute_url = request.build_absolute_uri('/')
    furniture_details_url = reverse('management:inventory:furniture-details', kwargs={'pk': pk})
    build_url = absolute_url + furniture_details_url
    return QRCodeHelper.generate_qrcode(build_url, True, f'{furniture if furniture else "Elemento-"+str(pk)}')
