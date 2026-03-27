import json
from datetime import datetime
from itertools import chain

from apps.members.models import Member
from django.conf import settings
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.contenttypes.models import ContentType
from django.core.exceptions import PermissionDenied
from django.core.paginator import Paginator
from django.db.models import Q
from django.http import HttpResponse, JsonResponse
from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse_lazy, reverse
from django.views.generic import ListView, CreateView, TemplateView, UpdateView, DetailView

from apps.classrooms.models import ClassRoom
from apps.reports.models import Report
from apps.reports.forms import ReportForm
from apps.inventory.models import Furniture, ElectronicDevice, InventoryItem
from apps.common.utils import ReportStatus, InventoryStatus, ExportReports, BaseRole, app_logs, AuditAction, SendEmail, \
    Notify


# Create your views here.


class ReportBaseMixin(LoginRequiredMixin):
    paginate_by = 10
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['report_status'] = self.request.GET.get('report_status','')
        context['element_status'] = self.request.GET.get('element_status','')
        context['search'] = self.request.GET.get('search','')
        selected_location = self.request.GET.get('selected_location')
        try:
            selected_location = int(selected_location)
        except (TypeError, ValueError):
            selected_location = 0
        context['selected_location'] = selected_location
        # Listados para los selects
        context['locations'] = ClassRoom.objects.all()
        context['report_status_list'] = ReportStatus.choices
        context['element_status_list'] = InventoryStatus.choices
        return context



class ReportListView(ReportBaseMixin, ListView):
    model = Report
    context_object_name = 'reports'
    template_name = 'reports/reports.html'
    paginate_by = 10
    def get_queryset(self):
        profile = getattr(self.request.user, 'teacher_profile', None)
        search = self.request.GET.get('search', '')
        selected_location = self.request.GET.get('selected_location')
        report_status = self.request.GET.get('report_status')
        element_status = self.request.GET.get('element_status')
        report_id = self.request.GET.get('report_id',0)

        try:
            selected_location = int(selected_location)
        except (TypeError, ValueError):
            selected_location = 0

        filters = Q()
        if report_id:
            filters &= Q(id=report_id)
        if search:
            filters &= Q(title__icontains=search)
        if selected_location:
            filters &= Q(assigned_to_id=selected_location)
        if report_status:
            filters &= Q(status=report_status)
        if element_status:
            furniture_ct = ContentType.objects.get_for_model(Furniture)
            device_ct = ContentType.objects.get_for_model(ElectronicDevice)
            furniture_ids = Furniture.objects.filter(status=element_status).values_list('id', flat=True)
            device_ids = ElectronicDevice.objects.filter(status=element_status).values_list('id', flat=True)
            filters &= Q(
                (Q(content_type=furniture_ct, object_id__in=furniture_ids)) |
                (Q(content_type=device_ct, object_id__in=device_ids))
            )
        return Report.objects.filter(filters).order_by('-created_at')


class ReportAllInventoryView(ReportBaseMixin,TemplateView):
    template_name = 'reports/reports-all-items.html'
    permission_required = 'reports.view_report'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        # --- parámetros GET ---
        raw_type = self.request.GET.get("selected_type")
        search = self.request.GET.get("search", "").strip()
        location = self.request.GET.get("selected_location")
        status = self.request.GET.get("element_status")

        # validar type para que no explote si mandan texto raro
        try:
            selected_type = int(raw_type) if raw_type else 0
        except (ValueError, TypeError):
            selected_type = 0

        # --- contexto base ---
        context["type_list"] = InventoryItem.objects.all()
        context["selected_type"] = selected_type

        # --- querysets base ---
        electronic_qs = ElectronicDevice.objects.all()
        furniture_qs = Furniture.objects.all()

        # --- restricción por rol docente ---
        is_teacher = self.request.user.is_teacher
        teacher_profile = getattr(self.request.user, "teacher_profile", None)

        if is_teacher and teacher_profile:
            electronic_qs = electronic_qs.filter(location__head_teacher=teacher_profile)
            furniture_qs = furniture_qs.filter(location__head_teacher=teacher_profile)

        # --- filtros dinámicos ---
        if search:
            electronic_qs = electronic_qs.filter(name__icontains=search)
            furniture_qs = furniture_qs.filter(name__icontains=search)

        if location:
            electronic_qs = electronic_qs.filter(location_id=location)
            furniture_qs = furniture_qs.filter(location_id=location)

        if status:
            electronic_qs = electronic_qs.filter(status=status)
            furniture_qs = furniture_qs.filter(status=status)

        if selected_type:
            electronic_qs = electronic_qs.filter(category_id=selected_type)
            furniture_qs = furniture_qs.filter(category_id=selected_type)

        # --- combinación y paginación ---
        all_element_inventory = list(chain(electronic_qs, furniture_qs))
        paginator = Paginator(all_element_inventory, self.paginate_by)
        page_number = self.request.GET.get("page")
        page_obj = paginator.get_page(page_number)

        context["page_obj"] = page_obj
        return context



class ReportCreateView(LoginRequiredMixin, CreateView):
    template_name = 'reports/report-create.html'
    model = Report
    form_class = ReportForm
    success_url = reverse_lazy('management:reports:report-list')



    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['element'] = self.__instance(**self.kwargs)[1]
        kwargs['request'] = self.request
        return kwargs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        _, element = self.__instance(**self.kwargs)
        context['element'] = element
        return context

    def form_valid(self, form):
        ABSOLUTE_URL = self.request.build_absolute_uri('/')

        to_emails = list(Member.objects.filter(role__name__in=[BaseRole.ADMIN, BaseRole.SUPER_ADMIN],).values_list('email', flat=True))
        current_user = self.request.user
        to_emails.append(current_user.email)

        _, element = self.__instance(**self.kwargs)
        form.instance.content_object = element
        form.instance.reported_by = current_user
        form.instance.assigned_to = element.location
        form.save()
        app_logs(action=AuditAction.CREATE, member=current_user, entity='Reportes',entity_id=form.instance.id)

        _redirect = f"{ABSOLUTE_URL}{reverse('management:reports:report-list')}?search={form.instance.title}&report_id={form.instance.id}"
        SendEmail.send_html_email(
            subject="Nuevo reporte creado",
            to_emails=to_emails,
            report_id=form.instance.id,
            redirect=_redirect,
            simulate=False
        )

        Notify.notify(
            request=self.request,
            message=f'Reporte creado con exito!',
        )

        return super().form_valid(form)

    def __instance(self, *args, **kwargs) -> tuple:
        if not kwargs.get('model'):
            raise AttributeError('Debes pasar el modelo')
        if not kwargs.get('pk'):
            raise AttributeError('Debes pasar el pk')
        MODELS_MAP = {
            'furniture': Furniture,
            'electronic_device': ElectronicDevice,
        }
        model = MODELS_MAP[kwargs['model']]
        element = get_object_or_404(model, pk=kwargs['pk'])
        return (model, element)

class ReportUptateView(LoginRequiredMixin, UpdateView):
    template_name = 'reports/report-create.html'
    model = Report
    form_class = ReportForm
    success_url = reverse_lazy('management:reports:report-list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['back_url'] = reverse('management:reports:report-list')
        context['is_updated'] = True
        context['element'] = self.object.content_object if self.object.pk else None
        return context
    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['request'] = self.request
        return kwargs


class ReportDetailView(LoginRequiredMixin, DetailView):
    template_name = 'reports/report-detail.html'
    model = Report
    context_object_name = 'report'



def create_note_per_report(request, report_pk):
    if request.method == 'POST':
        data = json.loads(request.body)
        note = data.get('note')
        report = get_object_or_404(Report, pk=report_pk)
        report.add_notes(request.user.first_name, note)
        return JsonResponse({'success': True, 'message': 'Nota agregada correctamente'})
    return JsonResponse({'success': False, 'error': 'Método no permitido'}, status=405)


@login_required
def export_excel(request):
    if not request.user.has_perm('listar_reporte'):
        raise PermissionDenied
    app_logs(action=AuditAction.EXPORT, member=request.user, entity='Reportes',description='El usuario descargó reportes')
    return ExportReports.export_excel(request)



