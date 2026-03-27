from functools import wraps

from django.core.exceptions import PermissionDenied
from django.shortcuts import redirect


def is_active_session(func):
    @wraps(func)
    def wrapper(request, *args, **kwargs):
        if request.user.is_authenticated:
            return redirect('management:dashboard')
        return func(request, *args, **kwargs)
    return wrapper


def require_permission(perm_name):
    def decorator(func):
        @wraps(func)
        def wrapper(request, *args, **kwargs):
            if request.user.has_perm(perm_name):
                return func(request, *args, **kwargs)
            raise PermissionDenied
        return wrapper
    return decorator