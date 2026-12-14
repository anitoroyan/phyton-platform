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
import secrets
from datetime import timedelta
from decimal import Decimal, InvalidOperation
from io import BytesIO
from urllib.parse import urlencode

import requests
from django.conf import settings
from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.db.models import Sum
from django.http import HttpResponse
from django.shortcuts import (
    render,
    redirect,
    get_object_or_404,
)
from django.template.loader import get_template
from django.utils import timezone
from django.views.decorators.http import require_POST
from xhtml2pdf import pisa

from .forms import (
    RegisterForm,
    LoginForm,
    ClientForm,
    CampaignForm,
    ProfileForm,
)
from .models import (
    Profile,
    Client,
    Campaign,
    SocialAccount,
    SubscriptionPlan,
    PaymentRecord,
    Invoice,
    Notification,
    Team,
)
from .permissions import admin_required
from .services import (
    create_subscription_invoice,
    calculate_campaign_metrics,
)


def get_sidebar_counts(user):
    return {
        "clients_count": Client.objects.filter(owner=user).count(),
        "campaigns_count": Campaign.objects.filter(owner=user).count(),
        "social_accounts_count": SocialAccount.objects.filter(owner=user).count(),
    }


def landing(request):
    plans = SubscriptionPlan.objects.filter(active=True).order_by("price")
    return render(request, "core/landing.html", {"plans": plans})


def privacy_policy_view(request):
    return render(request, "core/privacy_policy.html")


def terms_of_service_view(request):
    return render(request, "core/terms_of_service.html")


def data_deletion_view(request):
    return render(request, "core/data_deletion.html")


def contact_view(request):
    if request.method == "POST":
        messages.warning(request, "The contact form is not available yet. Please email phytonmarketingapp@gmail.com directly.")
        return redirect("contact")
    return render(request, "core/contact.html")


def about_view(request):
    html_code = """{% extends "core/base.html" %}
{% block title %}About Us — PHYTON{% endblock %}

{% block extra_css %}
<style>
    .about-shell { max-width: 1140px; margin: 48px auto 84px; padding: 0 24px; display: flex; flex-direction: column; gap: 36px; }
    .about-hero-box { background: linear-gradient(145deg, rgba(28, 22, 46, 0.94), rgba(14, 11, 24, 0.97)); border: 1px solid rgba(139, 92, 246, 0.25); border-radius: 26px; padding: 58px 52px; box-shadow: 0 28px 70px rgba(0, 0, 0, 0.55), 0 0 90px rgba(124, 58, 237, 0.14); display: grid; grid-template-columns: 1.2fr 0.8fr; gap: 48px; align-items: center; position: relative; overflow: hidden; }
    .about-hero-box::before { content: ""; position: absolute; top: -130px; left: -100px; width: 360px; height: 360px; background: radial-gradient(circle, rgba(139, 92, 246, 0.2), transparent 70%); pointer-events: none; }
    .about-pill { display: inline-flex; align-items: center; gap: 8px; font-size: 11.5px; font-weight: 700; letter-spacing: 0.08em; text-transform: uppercase; color: #c4b5fd; background: rgba(139, 92, 246, 0.14); border: 1px solid rgba(167, 139, 250, 0.3); padding: 6px 14px; border-radius: 999px; margin-bottom: 20px; }
    .pulse-dot { width: 7px; height: 7px; border-radius: 50%; background: #a78bfa; box-shadow: 0 0 10px #a78bfa; animation: pulseGlow 2s infinite; }
    @keyframes pulseGlow { 0%, 100% { transform: scale(1); opacity: 1; } 50% { transform: scale(1.45); opacity: 0.55; } }
    .about-hero-left h1 { font-size: 44px; font-weight: 800; line-height: 1.13; letter-spacing: -0.02em; color: #ffffff; margin: 0 0 18px; }
    .about-hero-left h1 span { background: linear-gradient(135deg, #c4b5fd, #7c3aed); -webkit-background-clip: text; -webkit-text-fill-color: transparent; }
    .about-hero-text { font-size: 16px; line-height: 1.7; color: #cbd5e1; margin: 0 0 28px; }
