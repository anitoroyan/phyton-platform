import logging
from functools import wraps

from django.contrib import messages
from django.contrib.auth.views import redirect_to_login
from django.core.exceptions import PermissionDenied
from django.shortcuts import redirect
from django.utils import timezone
from django.db import connection

from .models import SubscriptionPlan, SocialAccount


logger = logging.getLogger(__name__)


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

            plan_exists = SubscriptionPlan.objects.filter(
                code=getattr(profile, "plan", None),
                active=True
            ).exists()

            logger.warning(
                "SUBSCRIPTION DEBUG: "
                "database=%s user_id=%s "
                "profile_exists=%s active=%s "
                "start=%s end=%s plan=%s "
                "today=%s plan_exists=%s",
                connection.vendor,
                user.id,
                profile is not None,
                getattr(profile, "subscription_active", None),
                getattr(profile, "subscription_start", None),
                getattr(profile, "subscription_end", None),
                getattr(profile, "plan", None),
                timezone.localdate(),
                plan_exists,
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
