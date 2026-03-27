from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView, UpdateView, DeleteView, ListView
from apps.common.utils import AuditAction, app_logs
from apps.inventory.models import InventoryItem

class InventoryItemCreateView(LoginRequiredMixin, CreateView):
    model = InventoryItem
    fields = '__all__'
    success_url = reverse_lazy('management:inventory:furniture-types')
    template_name = 'inventory/furniture-type-create.html'

class InventoryItemListView(LoginRequiredMixin, ListView):
    model = InventoryItem
    template_name = 'inventory/furniture-type-list.html'
    context_object_name = 'furnitures_types'
    def form_valid(self, form):
        app_logs(action=AuditAction.CREATE, member=self.request.user, entity='Furniture Type(Categorias)')
        return super().form_valid(form)

class InventoryItemUpdateView(LoginRequiredMixin, UpdateView):
    model = InventoryItem
    fields = '__all__'
    success_url = reverse_lazy('management:inventory:furniture-types')
    template_name = 'inventory/furniture-type-create.html'
    slug_field = 'pk'
    slug_url_kwarg = 'pk'

    def form_valid(self, form):
        app_logs(action=AuditAction.UPDATE, member=self.request.user, entity='Furniture Type(Categorias)', entity_id=form.instance.id)
        return super().form_valid(form)
