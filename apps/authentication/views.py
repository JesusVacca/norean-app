from apps.members.models import Member
from django.contrib.auth import logout, login
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.utils.decorators import method_decorator
from django.views.generic import TemplateView, View, UpdateView

from apps.authentication.forms import LoginForm, ProfileForm
from apps.common.utils import is_active_session, Notify, AuditAction, app_logs
from apps.authentication.forms import profile_form

# Create your views here.




class ProfileUpdateView(LoginRequiredMixin, UpdateView):
    model = Member
    form_class = ProfileForm
    template_name = 'authentication/product-update.html'
    success_url = reverse_lazy('authentication:my-profile')
    slug_field = 'pk'
    slug_url_kwarg = 'pk'
    def form_valid(self, form):
        Notify.notify(self.request,'Datos actualizados con exito')
        return super().form_valid(form)


@method_decorator(is_active_session,name='dispatch')
class LoginView(View):
    def get(self, request, *args, **kwargs):
        return render(
            request,
            'authentication/login.html',{
                'form': LoginForm(),
            }
        )
    def post(self, request, *args, **kwargs):
        form = LoginForm(request.POST)
        if form.is_valid():
            auth_member = form.cleaned_data['auth_member']
            login(request, auth_member)
            app_logs(action=AuditAction.LOGIN, member=auth_member, entity='Authentication(Inicio de sesión)')
            return redirect('management:dashboard')
        else:
            for error_list in form.errors.values():
                for error in error_list:
                    Notify.notify(request, message=error, level='error')
        return redirect('authentication:login')

class LogoutView(LoginRequiredMixin,View):
    def get(self, request, *args, **kwargs):
        app_logs(action=AuditAction.LOGIN, member=request.user, entity='Authentication(Cierre de sesión)')
        logout(request)
        return redirect('authentication:login')


class ProfileView(LoginRequiredMixin,TemplateView):
    template_name = 'authentication/profile.html'


def custom_403_view(request, exception=None):
    return render(request, 'authentication/403.html',status=403)
