1
2
3
4
5
6
7
8
9
10
11
12
13
14
15
16
17
18
19
20
21
22
23
24
25
26
27
28
29
30
31
32
33
34
35
36
37
38
39
40
41
42
43
44
45
46
47
48
49
50
51
52
53
54
55
56
57
58
59
60
61
62
63
64
65
66
67
68
69
70
71
72
73
74
75
76
77
78
79
80
81
82
83
84
85
86
87
88
89
90
91
92
93
94
95
96
import uuid
from decimal import Decimal

from django.conf import settings
from django.db import models
from django.core.exceptions import ValidationError
from django.utils import timezone


class Profile(models.Model):
    ROLE_CHOICES = [
        ("specialist", "SMM specialist"),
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
        max_length=20,
        choices=ROLE_CHOICES,
        default="specialist"
    )
    language = models.CharField(
        max_length=2,
        choices=LANGUAGE_CHOICES,
        default="en"
    )
    plan = models.CharField(
        max_length=10,
        choices=PLAN_CHOICES,
        default="START"
    )
    subscription_active = models.BooleanField(default=False)
    subscription_start = models.DateField(null=True, blank=True)
    subscription_end = models.DateField(null=True, blank=True)
    company_name = models.CharField(max_length=200, blank=True)
    phone = models.CharField(max_length=30, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    @property
    def is_subscription_valid(self):
        today = timezone.localdate()
        return bool(
            self.subscription_active
            and self.subscription_start
            and self.subscription_end
            and self.subscription_start <= today <= self.subscription_end
        )

    @property
    def days_remaining(self):
        if not self.is_subscription_valid or not self.subscription_end:
            return 0
        delta = (self.subscription_end - timezone.localdate()).days
        return max(0, delta)

    def __str__(self):
        return self.user.username


class SubscriptionPlan(models.Model):
    code = models.CharField(max_length=10, unique=True)
    name = models.CharField(max_length=50)
    price = models.DecimalField(max_digits=12, decimal_places=2)
    currency = models.CharField(max_length=10, default="USD")
    account_limit = models.PositiveIntegerField(default=3)
    team_management = models.BooleanField(default=False)
    active = models.BooleanField(default=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


class Client(models.Model):
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="clients"
    )
    name = models.CharField(max_length=200)
