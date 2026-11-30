
from django.conf import settings
from django.db import models


class Profile(models.Model):

    ROLE_CHOICES = [
        ("user", "SMM specialist"),
        ("admin", "Platform admin"),
    ]

    PLAN_CHOICES = [
        ("START", "START"),
        ("PRO", "PRO"),
        ("AGENCY", "AGENCY"),
    ]

    LANGUAGE_CHOICES = [
        ("hy", "Հայերեն"),
        ("en", "English"),
        ("ru", "Русский"),
    ]

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="profile"
    )

    role = models.CharField(
        max_length=10,
        choices=ROLE_CHOICES,
        default="user"
    )

    plan = models.CharField(
        max
