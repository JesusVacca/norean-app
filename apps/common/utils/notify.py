from django.contrib import messages

class Notify:
    LEVELS ={
        'success': messages.SUCCESS,
        'warning': messages.WARNING,
        'error': messages.ERROR,
        'critical': messages.ERROR,
        'danger': messages.ERROR,
        'info': messages.INFO,
        'debug': messages.DEBUG,
    }

    @classmethod
    def notify(cls, request, message, level='success'):
        django_level = cls.LEVELS.get(level, messages.SUCCESS)
        messages.add_message(request, message=message, level=django_level)



