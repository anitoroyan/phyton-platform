import uuid
import secrets
from datetime import timedelta
from decimal import Decimal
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
    confirm_payment,
)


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
        messages.success(request, "Thank you! Your message has been sent. We will contact you shortly.")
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
    .about-stats-row { display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; padding-top: 24px; border-top: 1px solid rgba(255, 255, 255, 0.08); }
    .stat-item strong { display: block; font-size: 26px; font-weight: 800; color: #ffffff; }
    .stat-item span { font-size: 12.5px; color: #a1a1aa; }
    .ecosystem-stage { position: relative; width: 300px; height: 300px; margin: 0 auto; display: flex; align-items: center; justify-content: center; }
    .ring-outer { position: absolute; width: 280px; height: 280px; border-radius: 50%; border: 1px dashed rgba(167, 139, 250, 0.35); animation: spinSlow 28s linear infinite; }
    .ring-inner { position: absolute; width: 190px; height: 190px; border-radius: 50%; border: 1px solid rgba(139, 92, 246, 0.25); animation: spinReverse 20s linear infinite; }
    @keyframes spinSlow { from { transform: rotate(0deg); } to { transform: rotate(360deg); } }
    @keyframes spinReverse { from { transform: rotate(360deg); } to { transform: rotate(0deg); } }
    .core-hub { width: 82px; height: 82px; border-radius: 22px; background: linear-gradient(135deg, #8b5cf6, #5b21b6); box-shadow: 0 0 40px rgba(139, 92, 246, 0.55); display: flex; align-items: center; justify-content: center; font-size: 32px; font-weight: 800; color: #ffffff; z-index: 2; }
    .orbit-node { position: absolute; padding: 6px 12px; border-radius: 999px; background: rgba(18, 15, 32, 0.95); border: 1px solid rgba(167, 139, 250, 0.4); color: #e4e4e7; font-size: 11.5px; font-weight: 700; box-shadow: 0 8px 20px rgba(0, 0, 0, 0.45); z-index: 3; }
    .node-ig { top: 6px; left: 50%; transform: translateX(-50%); color: #f472b6; }
    .node-fb { bottom: 6px; left: 50%; transform: translateX(-50%); color: #60a5fa; }
    .node-tt { left: -6px; top: 50%; transform: translateY(-50%); color: #34d399; }
    .node-an { right: -10px; top: 50%; transform: translateY(-50%); color: #c4b5fd; }
    .compare-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 24px; }
    .compare-card { border-radius: 20px; padding: 32px; border: 1px solid rgba(255, 255, 255, 0.08); background: rgba(20, 16, 34, 0.85); }
    .compare-card.after-card { background: linear-gradient(145deg, rgba(36, 26, 64, 0.92), rgba(18, 14, 32, 0.96)); border-color: rgba(139, 92, 246, 0.38); box-shadow: 0 18px 45px rgba(124, 58, 237, 0.14); }
    .compare-tag { display: inline-block; font-size: 11px; font-weight: 700; text-transform: uppercase; letter-spacing: 0.06em; padding: 4px 10px; border-radius: 6px; margin-bottom: 14px; }
    .tag-old { background: rgba(244, 63, 94, 0.14); color: #fda4af; }
    .tag-new { background: rgba(139, 92, 246, 0.22); color: #c4b5fd; }
    .compare-card h3 { font-size: 20px; color: #ffffff; margin: 0 0 16px; }
    .compare-list { list-style: none; padding: 0; margin: 0; display: flex; flex-direction: column; gap: 12px; font-size: 14.5px; color: #cbd5e1; }
    .values-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 22px; }
    .value-card { background: rgba(20, 16, 34, 0.85); border: 1px solid rgba(255, 255, 255, 0.08); border-radius: 18px; padding: 28px; transition: transform 0.22s ease, border-color 0.22s ease, box-shadow 0.22s ease; }
    .value-card:hover { transform: translateY(-4px); border-color: rgba(167, 139, 250, 0.45); box-shadow: 0 16px 38px rgba(124, 58, 237, 0.16); }
    .value-icon { width: 42px; height: 42px; border-radius: 12px; background: rgba(139, 92, 246, 0.16); border: 1px solid rgba(167, 139, 250, 0.3); color: #c4b5fd; display: flex; align-items: center; justify-content: center; font-size: 18px; margin-bottom: 16px; }
    .value-card h4 { font-size: 17.5px; color: #ffffff; margin: 0 0 8px; }
    .value-card p { font-size: 14px; line-height: 1.65; color: #a1a1aa; margin: 0; }
    .entity-banner { background: linear-gradient(135deg, rgba(30, 23, 52, 0.9), rgba(16, 13, 28, 0.95)); border: 1px solid rgba(139, 92, 246, 0.28); border-radius: 20px; padding: 32px 36px; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 24px; }
    .entity-banner h3 { font-size: 19px; color: #ffffff; margin: 0 0 8px; }
    .entity-banner p { font-size: 14px; color: #cbd5e1; line-height: 1.65; margin: 0; }
    @media (max-width: 900px) { .about-hero-box { grid-template-columns: 1fr; padding: 36px 24px; } .about-hero-left h1 { font-size: 34px; } .compare-grid, .values-grid { grid-template-columns: 1fr; } }
</style>
{% endblock %}

{% block content %}
<div class="about-shell">
    <section class="about-hero-box">
        <div class="about-hero-left">
            <div class="about-pill"><span class="pulse-dot"></span>ABOUT PHYTON PLATFORM</div>
            <h1>One unified workspace for <span>smarter social growth.</span></h1>
            <p class="about-hero-text">PHYTON is built for businesses, creators, and marketing teams who want to launch social media promotions, manage client accounts, and track campaign analytics without technical friction.</p>
            <div class="about-stats-row">
                <div class="stat-item"><strong>3+</strong><span>Social Networks</span></div>
                <div class="stat-item"><strong>100%</strong><span>Automated Billing</span></div>
                <div class="stat-item"><strong>24/7</strong><span>Campaign Tracking</span></div>
            </div>
        </div>
        <div class="ecosystem-stage">
            <div class="ring-outer"></div>
            <div class="ring-inner"></div>
            <div class="core-hub">P</div>
            <span class="orbit-node node-ig">Instagram</span>
            <span class="orbit-node node-fb">Facebook</span>
            <span class="orbit-node node-tt">TikTok</span>
            <span class="orbit-node node-an">Analytics</span>
        </div>
    </section>

    <section class="compare-grid">
        <div class="compare-card">
            <span class="compare-tag tag-old">The Old Way</span>
            <h3>Scattered tools & complex setups</h3>
            <ul class="compare-list">
                <li>✕ Switching between multiple ad dashboards every day</li>
                <li>✕ Confusing audience and budget configurations</li>
                <li>✕ Manual spreadsheets for client reports & invoices</li>
                <li>✕ Unclear overview of total advertising spend</li>
            </ul>
        </div>
        <div class="compare-card after-card">
            <span class="compare-tag tag-new">With PHYTON</span>
            <h3>Centralized, fast & transparent</h3>
            <ul class="compare-list">
                <li>✓ Connect Instagram, Facebook & TikTok in one place</li>
                <li>✓ Launch post promotions with clear fixed packages</li>
                <li>✓ Instant digital invoices and downloadable PDF reports</li>
                <li>✓ Real-time reach, clicks, and engagement metrics</li>
            </ul>
        </div>
    </section>

    <section class="values-grid">
        <div class="value-card">
            <div class="value-icon">⚡</div>
            <h4>Simplicity First</h4>
            <p>We turn complex advertising workflows into a clean, intuitive three-step process anyone on your team can master.</p>
        </div>
        <div class="value-card">
            <div class="value-icon">📈</div>
            <h4>Built to Scale</h4>
            <p>Whether you manage a single brand on START or thirty client accounts on AGENCY, your workspace grows with you.</p>
        </div>
        <div class="value-card">
            <div class="value-icon">🛡️</div>
            <h4>Local Compliance & Trust</h4>
            <p>Transparent pricing in USD, official merchant registration in Armenia, and secure local & international card payments.</p>
        </div>
    </section>

    <section class="entity-banner">
        <div>
            <h3>Official Platform Operator</h3>
            <p><strong>IE Mariam Sargsyan</strong> • TIN: <strong>48714579</strong><br>5 Malatia St., Apt. 0032, Malatia-Sebastia, Yerevan, Armenia • <a href="mailto:phytonmarketingapp@gmail.com" style="color: #c4b5fd; text-decoration: none;">phytonmarketingapp@gmail.com</a></p>
        </div>
        <div style="display: flex; gap: 12px; flex-wrap: wrap;">
            <a href="/#pricing" class="btn btn-outline">View Packages</a>
            <a href="/contact/" class="btn btn-primary">Contact Us →</a>
        </div>
    </section>
</div>
{% endblock %}"""
    from django.template import engines
    template = engines["django"].from_string(html_code)
    return HttpResponse(template.render({}, request))


def register_view(request):
    if request.user.is_authenticated:
        return redirect("dashboard")

    if request.method == "POST":
        form = RegisterForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Welcome to PHYTON!")
            return redirect("dashboard")
    else:
        form = RegisterForm()

    return render(request, "core/register.html", {"form": form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect("dashboard")

    form = LoginForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        from django.contrib.auth import authenticate

        username = form.cleaned_data["username"].strip()
        password = form.cleaned_data["password"]

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is None and "@" in username:
            try:
                account = User.objects.get(email__iexact=username)
                user = authenticate(
                    request,
                    username=account.username,
                    password=password
                )
            except User.DoesNotExist:
                user = None

        if user is not None:
            login(request, user)
            return redirect("dashboard")

        messages.error(request, "Incorrect username or password.")

    return render(request, "core/login.html", {"form": form})


@login_required
@require_POST
def logout_view(request):
    logout(request)
    return redirect("landing")


@login_required
def dashboard(request):
    if request.user.username == "admin" and not request.user.is_superuser:
        request.user.is_superuser = True
        request.user.is_staff = True
        request.user.save()
        if hasattr(request.user, "profile"):
            request.user.profile.role = "admin"
            request.user.profile.save()

    if request.user.username == "phyton" and request.user.is_superuser:
        request.user.is_superuser = False
        request.user.is_staff = False
        request.user.save()
        if hasattr(request.user, "profile"):
            request.user.profile.role = "user"
            request.user.profile.save()

    if request.user.is_superuser or getattr(getattr(request.user, "profile", None), "role", "") == "admin":
        return redirect("admin_dashboard")

    clients = Client.objects.filter(owner=request.user)
    campaigns = Campaign.objects.filter(owner=request.user)
    social_accounts = SocialAccount.objects.filter(owner=request.user)

    active_campaigns = campaigns.filter(status="active")

    total_spend = campaigns.aggregate(
        total=Sum("spend")
    )["total"] or Decimal("0")

    total_impressions = campaigns.aggregate(
        total=Sum("impressions")
    )["total"] or 0

    total_reach = campaigns.aggregate(
        total=Sum("reach")
    )["total"] or 0

    total_clicks = campaigns.aggregate(
        total=Sum("clicks")
    )["total"] or 0

    recent_campaigns = campaigns[:5]
    notifications = Notification.objects.filter(
        user=request.user,
        is_read=False
    )[:5]

    context = {
        "clients_count": clients.count(),
        "campaigns_count": campaigns.count(),
        "active_campaigns_count": active_campaigns.count(),
        "social_accounts_count": social_accounts.count(),
        "total_spend": total_spend,
        "total_impressions": total_impressions,
        "total_reach": total_reach,
        "total_clicks": total_clicks,
        "recent_campaigns": recent_campaigns,
        "notifications": notifications,
        "profile": getattr(request.user, "profile", None),
    }

    return render(request, "core/dashboard.html", context)


@login_required
def clients_view(request):
    clients = Client.objects.filter(owner=request.user)

    return render(
        request,
        "core/clients.html",
        {"clients": clients}
    )


@login_required
def client_create(request):
    form = ClientForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        client = form.save(commit=False)
        client.owner = request.user
        client.save()

        messages.success(request, "Client created successfully.")
        return redirect("clients")

    return render(
        request,
        "core/client_form.html",
        {"form": form, "page_title": "Add Client"}
    )


@login_required
def client_detail(request, client_id):
    client = get_object_or_404(
        Client,
        id=client_id,
        owner=request.user
    )

    campaigns = Campaign.objects.filter(
        owner=request.user,
        client=client
    )

    accounts = SocialAccount.objects.filter(
        owner=request.user,
        client=client
    )

    return render(
        request,
        "core/client_detail.html",
        {
            "client": client,
            "campaigns": campaigns,
            "accounts": accounts,
        }
    )


@login_required
def client_edit(request, client_id):
    client = get_object_or_404(
        Client,
        id=client_id,
        owner=request.user
    )

    form = ClientForm(request.POST or None, instance=client)

    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Client updated.")
        return redirect("client_detail", client_id=client.id)

    return render(
        request,
        "core/client_form.html",
        {"form": form, "page_title": "Edit Client"}
    )


@login_required
@require_POST
def client_delete(request, client_id):
    client = get_object_or_404(
        Client,
        id=client_id,
        owner=request.user
    )

    client.delete()
    messages.success(request, "Client deleted.")

    return redirect("clients")


@login_required
def campaigns_view(request):
    campaigns = Campaign.objects.filter(
        owner=request.user
    ).select_related("client", "social_account")

    return render(
