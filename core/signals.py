
from django.conf import settings
from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import Profile, SubscriptionPlan


@receiver(post_save, sender=settings.AUTH_USER_MODEL)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        role = "admin" if instance.is_superuser else "specialist"

        Profile.objects.get_or_create(
            user=instance,
            defaults={"role": role}
        )


@receiver(post_save, sender=settings.AUTH_USER_MODEL)
def save_user_profile(sender, instance, **kwargs):
    if hasattr(instance, "profile"):
        instance.profile.save()



from django.db.models.signals import post_migrate


@receiver(post_migrate)
def create_default_subscription_plans(sender, **kwargs):
    if sender.name != "core":
        return
    defaults = [
        {"code": "START", "name": "START", "price": 9900, "account_limit": 3, "team_management": False, "description": "For individual specialists"},
        {"code": "PRO", "name": "PRO", "price": 19900, "account_limit": 10, "team_management": False, "description": "For professional specialists"},
        {"code": "AGENCY", "name": "AGENCY", "price": 39900, "account_limit": 30, "team_management": True, "description": "For growing agencies"},
    ]
    for plan in defaults:
        SubscriptionPlan.objects.get_or_create(code=plan["code"], defaults=plan)
