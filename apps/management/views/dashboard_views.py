from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.models import Group
from django.core.exceptions import PermissionDenied
from django.db.models import Count
from django.shortcuts import render
from django.urls import reverse
from django.utils import timezone
from django.views import View

from apps.reports.models import Report
from apps.audit.models import AuditLog
from apps.members.models import Member, StudentProfile, Role
from apps.inventory.models import Furniture, ElectronicDevice
from apps.common.utils import ChartBaseHelper, InventoryStatus, ReportStatus


class FurnitureQuantityChart(ChartBaseHelper):
    label_field = "category__name"
    def get_queryset(self):
        return  (
            Furniture.objects.values("category__name")
            .annotate(total=Count("id"))
            .order_by("category__name")
        )

class ElectronicDeviceChart(ChartBaseHelper):
    label_field = "category__name"
    chart_type = "bar"
    options = {
        "responsive": True,
        "scales": {
            "y": {
                "beginAtZero": True,
                "title": {"display": True, "text": "Cantidad"},
                "ticks": {
                    "stepSize": 1
                },
            },
            "x": {"title": {"display": True, "text": "Tipo de mueble"}},
        },
        "plugins": {
            "legend": {"display": False},
        },
    }

    def get_queryset(self):
        return (
            ElectronicDevice.objects.values("category__name")
            .annotate(total=Count("id"))
            .order_by("category__name")
        )

class DashboardView(LoginRequiredMixin,View):
    def get(self,request, *args, **kwargs):
        if request.user.is_student:
            return dashboard_student(request)
        if request.user.is_teacher:
            return dashboard_teacher(request)
        return dashboard(request)



def dashboard_student(request):
    profile = getattr(request.user,'student_profile',None)
    if profile:
        furniture = Furniture.objects.filter(assigned_to=profile).first()
        reports = Report.objects.filter(furniture_report=furniture)
    return render(
        request,
        'includes/dashbaord/dashboard_student.html',{
            'reports': reports,
            'furniture': furniture,
            'profile': profile,

        }
    )

def dashboard_teacher(request):
    teacher_profile = getattr(request.user,'teacher_profile',None)
    if not teacher_profile:
        raise PermissionDenied
    count_student = StudentProfile.objects.filter(classroom__head_teacher=teacher_profile).count()
    count_furniture = Furniture.objects.filter(location__head_teacher=teacher_profile).count()
    count_electronic = ElectronicDevice.objects.filter(location__head_teacher=teacher_profile).count()
    count_reports = Report.objects.filter(assigned_to__head_teacher=teacher_profile).count()

    reports = Report.objects.filter(assigned_to__head_teacher=teacher_profile)[:10]


    return render(
        request,
        'includes/dashbaord/dashboard_teacher.html',{
            'count_student': count_student,
            'count_furniture': count_furniture,
            'count_electronic': count_electronic,
            'count_reports': count_reports,
            'reports': reports,
        }
    )

def dashboard(request):
    count_inventory = Furniture.objects.all().count() + ElectronicDevice.objects.all().count()
    resent_members = Member.objects.all()[:10]


    return render(
        request,
        'includes/dashbaord/dashboard.html',{
            'count_members':Member.objects.all().count(),
            'count_inventory':count_inventory,
            'groups':(
                Role.objects.annotate(total=Count('members'))
            ),
            'audit_log':AuditLog.objects.all()[:10],
            'furniture_chart':FurnitureQuantityChart(),
            'electronic_device':ElectronicDeviceChart(),
            'resent_members':resent_members,
            'toast_data':toast_for_admin()
        }
    )



def toast_for_admin():
    """Genera notificaciones tipo 'toast' dinámicas para el panel del administrador."""
    now = timezone.now()
    # Contadores
    damaged_furniture = Furniture.objects.filter(status=InventoryStatus.DAMAGED).count()
    damaged_electronics = ElectronicDevice.objects.filter(status=InventoryStatus.DAMAGED).count()
    pending_reports = Report.objects.filter(status=ReportStatus.PENDING).count()
    expired_reports = Report.objects.filter(resolved_at__lt=now, status__in=[ReportStatus.PENDING, ReportStatus.IN_PROGRESS]).count()

    # Mapa de íconos por nivel
    ICONS_BY_LEVEL = {
        "info": "bi bi-info-circle",
        "warning": "bi bi-exclamation-circle",
        "danger": "bi bi-x-circle",
        "success": "bi bi-check-circle",
    }

    def make_toast(message, level="info", link=None):
        """Crea un diccionario con los datos de un toast."""
        return {
            "icon": ICONS_BY_LEVEL.get(level, ICONS_BY_LEVEL["info"]),
            "message": message,
            "level": level,
            **({"link": link} if link else {}),
        }

    toasts = []

    if expired_reports:
        toasts.append(make_toast(
            message=f"Hay {expired_reports} reporte(s) expirado(s)",
            level="danger"
        ))

    if damaged_furniture:
        toasts.append(make_toast(
            message=f"Hay {damaged_furniture} mobiliario(s) en mal estado",
            level="danger",
            link=f'{reverse("management:inventory:furnitures")}?status={InventoryStatus.DAMAGED}'
        ))

    if damaged_electronics:
        toasts.append(make_toast(
            message=f"Hay {damaged_electronics} electrónico(s) en mal estado",
            level="danger",
            link=f'{reverse("management:inventory:electronics")}?status={InventoryStatus.DAMAGED}'
        ))

    if pending_reports:
        toasts.append(make_toast(
            message=f"Hay {pending_reports} reporte(s) pendiente(s)",
            level="warning",
            link=f'{reverse("management:reports:report-list")}?report_status={ReportStatus.PENDING}'
        ))

    return toasts