from django.utils.timezone import datetime

from django.shortcuts import get_object_or_404
from django.views.generic import TemplateView
from apps.members.models import Member



class CertificateView(TemplateView):
    template_name = 'management/paz-y-salvo.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        member_id = self.kwargs['member_id']
        member = get_object_or_404(Member, id=member_id)
        context['member'] = member
        context['current_date'] = datetime.now()
        context['current_user'] = self.request.user
        return context


