from apps.classrooms.models import ClassRoom
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseRedirect
from django.urls import reverse_lazy, reverse
from django.views.generic import ListView, CreateView, UpdateView, TemplateView, DetailView
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin

from apps.inventory.models import ElectronicDevice
from apps.inventory.forms import ElectronicForm
from apps.common.utils import AuditAction, app_logs, QRCodeHelper


class ElectronicListView(LoginRequiredMixin, PermissionRequiredMixin,ListView):
    model = ElectronicDevice
    context_object_name = 'electronics'
    template_name = 'inventory/electronic-list.html'
    permission_required = 'listar_dispositivo'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['classrooms'] = ClassRoom.objects.all()
        selected_classroom = self.request.GET.get('selected_classroom')
        try:
            selected_classroom = int(selected_classroom)
        except (TypeError, ValueError):
            selected_classroom = 0
        context['selected_classroom'] = selected_classroom
        return context

    def get_queryset(self):
        status = self.request.GET.get('status','')
        queryset = ElectronicDevice.objects.all().order_by('-created_at')
        selected_classroom = self.request.GET.get('selected_classroom',0)
        if selected_classroom:
            queryset = queryset.filter(location_id=selected_classroom)
            print('Entraa')
        if status:
            queryset = queryset.filter(status=status)
        return queryset

class ElectronicCreateView(LoginRequiredMixin,PermissionRequiredMixin, CreateView):
    template_name = 'inventory/electronic-create.html'
    form_class = ElectronicForm
    success_url = reverse_lazy('management:inventory:electronics')
    permission_required = 'crear_dispositivo'

    def form_valid(self, form):
        quantity = form.cleaned_data.get('quantity',1)
        if quantity > 1:
            elements = [
                ElectronicDevice(
                    status=form.instance.status,
                    created_by=self.request.user,
                    category=form.instance.category,
                    brand=form.instance.brand,
                    location=form.instance.location,
                    observations=form.instance.observations,
                    specifications=form.instance.specifications,
                )
                for _ in range(quantity)
            ]
            ElectronicDevice.objects.bulk_create(elements)
            app_logs(action=AuditAction.CREATE, member=self.request.user, entity='Electronic Device Type(Electronicos)', description=f'Se crearón {quantity} electronicos')
            return HttpResponseRedirect(self.success_url)

        form.instance.created_by = self.request.user
        app_logs(action=AuditAction.CREATE, member=self.request.user, entity='Electronic Device Type(Electronicos)')
        return super().form_valid(form)

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['request'] = self.request
        return kwargs

class ElectronicUptadeView(LoginRequiredMixin,PermissionRequiredMixin, UpdateView):
    template_name = 'inventory/electronic-create.html'
    form_class = ElectronicForm
    success_url = reverse_lazy('management:inventory:electronics')
    model = ElectronicDevice
    slug_field = 'pk'
    slug_url_kwarg = 'pk'
    permission_required = 'editar_dispositivo'

    def form_valid(self, form):
        app_logs(action=AuditAction.UPDATE, member=self.request.user, entity='Electronic Device Type(Electronicos)', entity_id=form.instance.id)
        return super().form_valid(form)


class ElectronicDetailView(DetailView):
    model = ElectronicDevice
    context_object_name = 'furniture'
    template_name = 'inventory/furniture-details.html'
    slug_field = 'pk'
    slug_url_kwarg = 'pk'



@login_required
def qr_electronic_view(request, pk):
    electronic = ElectronicDevice.objects.filter(pk=pk).first()
    absolute_url = request.build_absolute_uri('/')
    electronic_details_url = reverse('management:inventory:electronic-details', kwargs={'pk': pk})
    build_url = absolute_url + electronic_details_url
    return QRCodeHelper.generate_qrcode(build_url, True, f'{electronic if electronic else f"Elemento-{electronic.pk}"}')
