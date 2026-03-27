from datetime import datetime
from django.db.models import Q
from django.http import HttpResponse
from openpyxl import Workbook
from openpyxl.styles import Font
from openpyxl.utils import get_column_letter
from apps.reports.models import Report


class ExportReports:
    @staticmethod
    def export_excel(request):
        from apps.inventory.models import Furniture, ElectronicDevice
        from django.contrib.contenttypes.models import ContentType

        # --- Capturar filtros del request ---
        search = request.GET.get('search', '').strip()
        report_status = request.GET.get('report_status', '').strip()
        element_status = request.GET.get('element_status', '').strip()
        selected_location = request.GET.get('selected_location', '').strip()

        print("🟦 Parámetros GET:", request.GET)

        filters = Q()

        # --- Aplicar filtros dinámicamente ---
        if search:
            filters &= Q(title__icontains=search)

        if report_status:
            filters &= Q(status=report_status)

        if selected_location.isdigit() and int(selected_location) > 0:
            filters &= Q(assigned_to_id=int(selected_location))

        if element_status:
            try:
                furniture_ct = ContentType.objects.get_for_model(Furniture)
                device_ct = ContentType.objects.get_for_model(ElectronicDevice)

                furniture_ids = Furniture.objects.filter(
                    status=element_status
                ).values_list('id', flat=True)

                device_ids = ElectronicDevice.objects.filter(
                    status=element_status
                ).values_list('id', flat=True)

                filters &= (
                    Q(content_type=furniture_ct, object_id__in=furniture_ids)
                    | Q(content_type=device_ct, object_id__in=device_ids)
                )
            except Exception as e:
                print(f"⚠️ Error al filtrar por estado del elemento: {e}")

        # --- Obtener queryset ---
        # Si no hay filtros (todos vacíos), se traerán todos los registros
        queryset = Report.objects.filter(filters).values_list(
            'title',
            'reported_by__first_name',
            'status',
            'created_at',
            'resolved_at',
            'assigned_to__name',
            'assigned_to__label',
            'description',
        )

        # --- Crear Workbook Excel ---
        wb = Workbook()
        ws = wb.active
        ws.title = 'Reportes'

        headers = [
            'Nombre del reporte',
            'Reportado por',
            'Estado del reporte',
            'Fecha de creación',
            'Fecha de solución',
            'Aula',
            'Sección',
            'Descripción',
        ]
        ws.append(headers)

        # Dar formato a encabezados
        for i, header in enumerate(headers, start=1):
            col_letter = get_column_letter(i)
            ws.column_dimensions[col_letter].width = max(15, len(header) + 2)
        for cell in ws[1]:
            cell.font = Font(bold=True)

        # --- Llenar datos ---
        for row in queryset:
            row = list(row)
            for i, value in enumerate(row):
                if isinstance(value, datetime):
                    row[i] = value.strftime('%d/%m/%Y')
            ws.append(row)

        # --- Enviar respuesta ---
        response = HttpResponse(
            content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
        )
        filename = f'reportes-{datetime.now().strftime("%Y-%m-%d_%H-%M")}.xlsx'
        response['Content-Disposition'] = f'attachment; filename="{filename}"'
        wb.save(response)

        return response
