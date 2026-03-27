from django.urls import path, include
from . import views
app_name = 'management'

urlpatterns = [
    path('classroom/', include('apps.classrooms.urls', namespace='classrooms')),
    path('members/', include('apps.members.urls', namespace='members')),
    path('inventory/', include('apps.inventory.urls', namespace='inventory')),
    path('reports/', include('apps.reports.urls', namespace='reports')),
    path('dashboard/', view=views.DashboardView.as_view(), name='dashboard'),
    path('config/', view=views.AppConfigView.as_view(), name='app-config'),

    path('roles/', view=views.RoleListView.as_view(), name='role-list'),
    path('roles/create/', view=views.RoleCreateView.as_view(), name='role-create'),
    path('roles/update/<int:pk>/', view=views.RoleUpdateView.as_view(), name='role-update'),
    path('roles/delete/<int:pk>/', view=views.delete_role_view, name='role-delete'),

    path('paz-y-salvo-institucional/<int:member_id>/', view=views.CertificateView.as_view(), name='paz-y-salvo-institucional'),

]