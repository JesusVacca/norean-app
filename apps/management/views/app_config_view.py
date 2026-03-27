from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import UpdateView
from apps.management.models import AppConfig
from apps.management.forms import AppConfigForm
from apps.common.utils import Notify
# Create your views here.

class AppConfigView(LoginRequiredMixin, UpdateView):
    model = AppConfig
    success_url = reverse_lazy('management:app-config')
    template_name = 'management/app-config.html'
    form_class = AppConfigForm

    def get_object(self, queryset=None):
        return AppConfig.objects.first()
    def form_valid(self, form):
        Notify.notify(request=self.request,message='Configuración guardada exitosamente')
        return super().form_valid(form)





