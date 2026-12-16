from functools import wraps

from django.contrib import messages
from django.contrib.auth.views import redirect_to_login
from django.core.exceptions import PermissionDenied
from django.shortcuts import redirect
from django.utils import timezone

from .models import SubscriptionPlan, SocialAccount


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


# ACTIVE SUBSCRIPTION CHECK

def has_active_subscription(user):
    if not user.is_authenticated or not user.is_active:
        return False

    profile = getattr(user, "profile", None)

    if not profile or not profile.subscription_active:
        return False

    today = timezone.localdate()

    if not profile.subscription_end:
        return False

    if profile.subscription_end < today:
        return False

    if profile.subscription_start:
        if profile.subscription_start > today:
            return False

    return SubscriptionPlan.objects.filter(
        code=profile.plan,
        active=True
    ).exists()


# SUBSCRIPTION PERMISSION

def subscription_required(view_func):
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        user = request.user

        if not user.is_authenticated:
            return redirect_to_login(request.get_full_path())

        if not user.is_active:
            raise PermissionDenied("Account is inactive.")

                if not has_active_subscription(user):
            profile = getattr(user, "profile", None)

            print(
                "SUBSCRIPTION DEBUG:",
                "user_id=", user.id,
                "profile_exists=", profile is not None,
                "active=", getattr(profile, "subscription_active", None),
                "start=", getattr(profile, "subscription_start", None),
                "end=", getattr(profile, "subscription_end", None),
                "plan=", getattr(profile, "plan", None),
                "today=", timezone.localdate(),
                "plan_exists=", SubscriptionPlan.objects.filter(
                    code=getattr(profile, "plan", None),
                    active=True
                ).exists(),
                flush=True
            )

            messages.warning(
                request,
                "An active subscription is required."
            )
            return redirect("packages")

        return view_func(request, *args, **kwargs)

    return wrapper


# SOCIAL ACCOUNT LIMIT

def get_account_limit(user):
    if not has_active_subscription(user):
        return 0

    plan = SubscriptionPlan.objects.filter(
        code=user.profile.plan,
        active=True
    ).first()

    return plan.account_limit if plan else 0


def can_connect_social_account(user):
    limit = get_account_limit(user)

    if limit <= 0:
        return False

    account_count = SocialAccount.objects.filter(
        owner=user
    ).count()

    return account_count < limit
