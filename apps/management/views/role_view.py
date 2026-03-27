from apps.common.utils import Notify
from apps.management.forms import RoleForm
from django.contrib.auth.decorators import login_required
from django.db.models import Count
from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from django.urls import reverse_lazy
from django.views.decorators.http import require_http_methods
from django.views.generic import ListView, CreateView, UpdateView, View
from apps.members.models import Role, AppPermission


class RoleListView(ListView):
    model = Role
    template_name = 'management/role/list.html'
    context_object_name = 'roles'
    paginate_by = 10

    def get_queryset(self):
        return (
            Role.objects
            .annotate(count=Count('members'))
            .order_by('name')
        )


def load_app_permission():
    permissions_map = {}
    for perm in AppPermission.objects.all():
        permissions_map.setdefault(perm.model.name, []).append(
            {
                'id': perm.id,
                'code': perm.code,
                'description': perm.description,
            }
        )
    return permissions_map


class RoleCreateView(CreateView):
    model = Role
    template_name = 'management/role/create.html'
    form_class = RoleForm
    success_url = reverse_lazy('management:role-list')
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['permissions_map'] = load_app_permission()
        return context


class RoleUpdateView(UpdateView):
    model = Role
    form_class = RoleForm
    success_url = reverse_lazy('management:role-list')
    template_name = 'management/role/create.html'
    slug_url_kwarg = 'pk'
    slug_field = 'pk'
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['permissions_map'] = load_app_permission()
        context['permissions_selectd'] = self.object.permissions.values_list('id', flat=True)
        return context

    def form_valid(self, form):
        Notify.notify(
            self.request,
            'Rol actualizado con exito'
        )
        return super().form_valid(form)




@login_required
@require_http_methods(["DELETE"])
def delete_role_view(request, pk):
    role = get_object_or_404(Role, pk=pk)
    if role.members.exists():
        return JsonResponse(
            {"message": "No se puede eliminar el rol, cuenta con usuarios asociados"},
            status=400
        )
    role.delete()
    return JsonResponse({"message": "Rol eliminado con éxito"}, status=200)


