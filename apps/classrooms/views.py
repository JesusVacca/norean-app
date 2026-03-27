from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.urls import reverse_lazy
from django.views.generic  import ListView, CreateView, UpdateView
# Create your views here.

from apps.classrooms.models import ClassRoom
from apps.classrooms.forms import ClassRoomForm
from apps.common.utils import AuditAction, app_logs, require_permission


class ClassroomListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    model = ClassRoom
    template_name = 'classrooms/classroom-list.html'
    permission_required = 'listar_aula'
    context_object_name = 'classrooms'
    paginate_by = 10

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['search'] = self.request.GET.get('search','')
        return context

    def get_queryset(self):
        queryset = ClassRoom.objects.all().order_by('-created_at')
        search = self.request.GET.get('search','')
        if search:
            queryset = queryset.filter(name__icontains=search)
        return queryset


class ClassRoomCreateView(LoginRequiredMixin,PermissionRequiredMixin, CreateView):
    model = ClassRoom
    template_name = 'classrooms/classroom-create.html'
    success_url = reverse_lazy('management:classrooms:classrooms-list')
    form_class = ClassRoomForm
    permission_required = 'crear_aula'

    def form_valid(self, form):
        form.instance.created_by = self.request.user
        form.save()
        app_logs(action=AuditAction.CREATE, member=self.request.user, entity='Classroom(Aulas)', entity_id=form.instance.id)
        return super().form_valid(form)


class ClassRoomUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = ClassRoom
    template_name = 'classrooms/classroom-create.html'
    success_url = reverse_lazy('management:classrooms:classrooms-list')
    form_class = ClassRoomForm
    permission_required = 'editar_aula'

    def form_valid(self, form):
        app_logs(action=AuditAction.UPDATE, member=self.request.user, entity='Classroom(Aulas)', entity_id=form.instance.id)
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['form_title'] = 'Actulaizar aula'
        context['button_text'] = 'Actualizar'
        return context