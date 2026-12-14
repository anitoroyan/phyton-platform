
from functools import wraps

from django.contrib.auth.views import redirect_to_login
from django.core.exceptions import PermissionDenied


def specialist_required(view_func):
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        user = request.user

        if not user.is_authenticated:
            return redirect_to_login(request.get_full_path())

        if not user.is_active:
            raise PermissionDenied("Account is inactive.")

        profile = getattr(user, "profile", None)

        if not profile or profile.role != "specialist":
            raise PermissionDenied("Specialist access required.")

        return view_func(request, *args, **kwargs)

    return wrapper


def admin_required(view_func):
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        user = request.user

        if not user.is_authenticated:
            return redirect_to_login(request.get_full_path())

        if not user.is_active:
            raise PermissionDenied("Account is inactive.")

        if not user.is_superuser:
            profile = getattr(user, "profile", None)

            if (
                not user.is_staff
                or not profile
                or profile.role != "admin"
            ):
                raise PermissionDenied(
                    "Administrator access required."
                )

        return view_func(request, *args, **kwargs)

    return wrapper
