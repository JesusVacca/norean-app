from django.urls import path
from . import views

app_name = 'reports'
urlpatterns = [
    path('', views.ReportListView.as_view(), name='report-list'),
    path('export-excel', views.export_excel, name='export-excel'),
    path('create/', views.ReportAllInventoryView.as_view(), name='report-all-inventory'),
    path('create/form/<str:model>/element/<int:pk>/', views.ReportCreateView.as_view(), name='report-create'),
    path('update/<int:pk>/', views.ReportUptateView.as_view(), name='report-update'),
    path('create-note/<int:report_pk>/', views.create_note_per_report, name='report-create-note'),
    path('details/<int:pk>/', views.ReportDetailView.as_view(), name='report-details'),
]