
from functools import wraps

from django.contrib import messages
from django.shortcuts import redirect

from .models import Profile


def specialist_required(view_func):
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect("login")

        profile = getattr(request.user, "profile", None)

        if not profile or profile.role != "specialist":
            messages.error(request, "You do not have permission.")
            return redirect("dashboard")

        return view_func(request, *args, **kwargs)

    return wrapper


def admin_required(view_func):
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect("login")

        profile = getattr(request.user, "profile", None)

        if not request.user.is_superuser and (
            not profile or profile.role != "admin"
        ):
            messages.error(request, "Administrator access required.")
            return redirect("dashboard")

        return view_func(request, *args, **kwargs)

    return wrapper
