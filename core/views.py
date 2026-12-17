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

from .permissions import (
    admin_required,
    subscription_required,
    has_active_subscription,
    get_account_limit,
    can_connect_social_account,
)

from .services import (
    create_subscription_invoice,
    calculate_campaign_metrics,
    confirm_payment,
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
    from django.core.mail import EmailMessage
    from django.core.validators import validate_email
    from django.core.exceptions import ValidationError
    import logging

    if request.method == "POST":
        first_name = request.POST.get("first_name", "").strip()
        last_name = request.POST.get("last_name", "").strip()
        email = request.POST.get("email", "").strip()
        message = request.POST.get("message", "").strip()

        if (
            not all([first_name, last_name, email, message])
            or len(first_name) > 100
            or len(last_name) > 100
            or len(email) > 254
            or len(message) > 5000
        ):
            messages.error(request, "Please enter valid information.")
            return redirect("contact")

        try:
            validate_email(email)
        except ValidationError:
            messages.error(request, "Invalid email address.")
            return redirect("contact")

        try:
            sent = EmailMessage(
                subject="PHYTON Marketing - New message",
                body=(
                    f"First name: {first_name}\n"
                    f"Last name: {last_name}\n"
                    f"Email: {email}\n\n"
                    f"Message:\n{message}"
                ),
                from_email=settings.DEFAULT_FROM_EMAIL,
                to=["phytonmarketingapp@gmail.com"],
                reply_to=[email],
            ).send(fail_silently=False)

            if sent:
                messages.success(
                    request,
                    "Your message has been sent successfully!"
                )
            else:
                messages.error(
                    request,
                    "Unable to send message. Please try again."
                )

        except Exception:
            logging.getLogger(__name__).exception(
                "Contact email failed"
            )
            messages.error(
                request,
                "Unable to send message. Please try again."
            )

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
            except (User.DoesNotExist, User.MultipleObjectsReturned):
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
    if request.user.is_superuser or (
        request.user.is_staff
        and getattr(getattr(request.user, "profile", None), "role", "") == "admin"
    ):
        return redirect("admin_dashboard")

    campaigns = Campaign.objects.filter(owner=request.user)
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
        **get_sidebar_counts(request.user),
        "active_campaigns_count": active_campaigns.count(),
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
        {
            **get_sidebar_counts(request.user),
            "clients": clients,
        }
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
        {
            **get_sidebar_counts(request.user),
            "form": form,
            "page_title": "Add Client",
        }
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
            **get_sidebar_counts(request.user),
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
        {
            **get_sidebar_counts(request.user),
            "form": form,
            "page_title": "Edit Client",
        }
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
        request,
        "core/campaigns.html",
        {
            **get_sidebar_counts(request.user),
            "campaigns": campaigns,
        }
    )


@login_required
@subscription_required
def campaign_create(request):
    form = CampaignForm(
        request.POST or None,
        owner=request.user
    )

    if request.method == "POST" and form.is_valid():
        campaign = form.save(commit=False)
        campaign.owner = request.user
        campaign.save()

        messages.success(request, "Campaign created.")
        return redirect("campaigns")

    return render(
        request,
        "core/campaign_form.html",
        {
            **get_sidebar_counts(request.user),
            "form": form,
            "page_title": "Create Campaign",
        }
    )

@login_required
def campaign_detail(request, campaign_id):
    campaign = get_object_or_404(
        Campaign.objects.select_related("client"),
        id=campaign_id,
        owner=request.user
    )

    metrics = calculate_campaign_metrics(campaign)

    return render(
        request,
        "core/campaign_detail.html",
        {
            **get_sidebar_counts(request.user),
            "campaign": campaign,
            "metrics": metrics,
        }
    )


@login_required
@subscription_required
def campaign_edit(request, campaign_id):
    campaign = get_object_or_404(
        Campaign,
        id=campaign_id,
        owner=request.user
    )

    form = CampaignForm(
        request.POST or None,
        instance=campaign,
        owner=request.user
    )

    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Campaign updated.")
        return redirect("campaign_detail", campaign_id=campaign.id)

    return render(
        request,
        "core/campaign_form.html",
        {
            **get_sidebar_counts(request.user),
            "form": form,
            "page_title": "Edit Campaign",
        }
    )


@login_required
@require_POST
def campaign_delete(request, campaign_id):
    campaign = get_object_or_404(
        Campaign,
        id=campaign_id,
        owner=request.user
    )

    campaign.delete()
    messages.success(request, "Campaign deleted.")

    return redirect("campaigns")


@login_required
def social_accounts_view(request):
    accounts = SocialAccount.objects.filter(
        owner=request.user
    ).select_related("client")

    clients = Client.objects.filter(owner=request.user)

    return render(
        request,
        "core/social_accounts.html",
        {
            **get_sidebar_counts(request.user),
            "accounts": accounts,
            "clients": clients,
            "meta_configured": bool(
                settings.META_APP_ID and settings.META_APP_SECRET
            ),
            "tiktok_configured": bool(
                settings.TIKTOK_CLIENT_KEY and settings.TIKTOK_CLIENT_SECRET
            ),
        }
    )


def save_connected_social_account(
    user,
    platform,
    external_account_id,
    defaults
):
    from django.db import transaction

    with transaction.atomic():
        profile = Profile.objects.select_for_update().filter(
            user=user
        ).first()

        if not profile:
            return False

        accounts = SocialAccount.objects.filter(owner=user)

        existing = accounts.filter(
            platform=platform,
            external_account_id=external_account_id
        ).first()

        if existing:
            for field, value in defaults.items():
                setattr(existing, field, value)

            existing.save(update_fields=list(defaults.keys()))
            return True

        if has_active_subscription(user):
            limit = get_account_limit(user)
        else:
            plan = SubscriptionPlan.objects.filter(
                code="START",
                active=True
            ).first()

            limit = plan.account_limit if plan else 0

        if accounts.count() >= limit:
            return False

        SocialAccount.objects.create(
            owner=user,
            platform=platform,
            external_account_id=external_account_id,
            **defaults
        )

        return True


@login_required
def meta_oauth_start(request):
    if has_active_subscription(request.user):
        limit = get_account_limit(request.user)
    else:
        plan = SubscriptionPlan.objects.filter(
            code="START",
            active=True
        ).first()
        limit = plan.account_limit if plan else 0

    if SocialAccount.objects.filter(owner=request.user).count() >= limit:
        messages.warning(
            request,
            f"Your social account limit ({limit}) has been reached. Please upgrade your plan or remove an existing account."
        )
        return redirect("social_accounts")
    if not settings.META_APP_ID or not settings.META_APP_SECRET:
        messages.error(
            request,
            "Meta App credentials are not configured yet."
        )
        return redirect("social_accounts")

    state = secrets.token_urlsafe(24)
    request.session["meta_oauth_state"] = state

    scopes = [
        "public_profile",
        "email",
        "business_management",
        "pages_show_list",
        "pages_read_engagement",
        "pages_manage_posts",
        "instagram_basic",
        "instagram_content_publish",
        "ads_management",
        "ads_read",
    ]

    params = {
        "client_id": settings.META_APP_ID,
        "redirect_uri": settings.META_REDIRECT_URI,
        "state": state,
        "scope": ",".join(scopes),
        "response_type": "code",
    }

    auth_url = (
        "https://www.facebook.com/v21.0/dialog/oauth?"
        + urlencode(params)
    )

    return redirect(auth_url)


@login_required
def instagram_oauth_start(request):
    if has_active_subscription(request.user):
        limit = get_account_limit(request.user)
    else:
        plan = SubscriptionPlan.objects.filter(
            code="START",
            active=True
        ).first()
        limit = plan.account_limit if plan else 0

    if SocialAccount.objects.filter(owner=request.user).count() >= limit:
        messages.warning(
            request,
            f"Your social account limit ({limit}) has been reached. Please upgrade your plan or remove an existing account."
        )
        return redirect("social_accounts")
    if not settings.META_APP_ID or not settings.META_APP_SECRET:
        messages.error(
            request,
            "Meta App credentials are not configured yet."
        )
        return redirect("social_accounts")

    state = secrets.token_urlsafe(24)
    request.session["meta_oauth_state"] = state

    params = {
        "client_id": settings.META_APP_ID,
        "redirect_uri": settings.META_REDIRECT_URI,
        "state": state,
        "config_id": "1677561787384377",
        "response_type": "code",
        "override_default_response_type": "true",
    }

    auth_url = (
        "https://www.facebook.com/v21.0/dialog/oauth?"
        + urlencode(params)
    )

    return redirect(auth_url)


@login_required
def meta_oauth_callback(request):
    error = request.GET.get("error")

    if error:
        error_desc = request.GET.get(
            "error_description",
            "Authorization cancelled."
        )

        messages.error(
            request,
            f"Meta authorization failed: {error_desc}"
        )

        return redirect("social_accounts")

    code = request.GET.get("code")
    state = request.GET.get("state")
    saved_state = request.session.pop("meta_oauth_state", None)

    if not code or not state or state != saved_state:
        messages.error(
            request,
            "Invalid OAuth state. Please try connecting again."
        )
        return redirect("social_accounts")

    try:
        token_resp = requests.get(
            "https://graph.facebook.com/v21.0/oauth/access_token",
            params={
                "client_id": settings.META_APP_ID,
                "redirect_uri": settings.META_REDIRECT_URI,
                "client_secret": settings.META_APP_SECRET,
                "code": code,
            },
            timeout=15,
        )

        token_data = token_resp.json()
        short_token = token_data.get("access_token")

        if not short_token:
            messages.error(
                request,
                "Could not obtain access token from Meta."
            )
            return redirect("social_accounts")

        long_resp = requests.get(
            "https://graph.facebook.com/v21.0/oauth/access_token",
            params={
                "grant_type": "fb_exchange_token",
                "client_id": settings.META_APP_ID,
                "client_secret": settings.META_APP_SECRET,
                "fb_exchange_token": short_token,
            },
            timeout=15,
        )

        long_data = long_resp.json()
        user_token = long_data.get("access_token", short_token)

        request.session["meta_user_token"] = user_token

        expires_in = long_data.get("expires_in")

        expires_at = (
            timezone.now() + timedelta(seconds=int(expires_in))
            if expires_in
            else timezone.now() + timedelta(days=60)
        )

        pages_resp = requests.get(
            "https://graph.facebook.com/v21.0/me/accounts",
            params={
                "fields": "id,name,access_token,instagram_business_account{id,username,name}",
                "access_token": user_token,
            },
            timeout=15,
        )

        pages_json = pages_resp.json()
        pages_data = pages_json.get("data", [])

        if not pages_data:
            biz_resp = requests.get(
                "https://graph.facebook.com/v21.0/me/businesses",
                params={
                    "fields": "owned_pages{id,name,access_token,instagram_business_account{id,username,name}},client_pages{id,name,access_token,instagram_business_account{id,username,name}}",
                    "access_token": user_token,
                },
                timeout=15,
            )

            for biz in biz_resp.json().get("data", []):
                pages_data.extend(
                    biz.get("owned_pages", {}).get("data", [])
                )

                pages_data.extend(
                    biz.get("client_pages", {}).get("data", [])
                )

        connected_count = 0
        skipped_count = 0
        seen_ids = set()

        for page in pages_data:
            page_id = page.get("id")

            if not page_id or page_id in seen_ids:
                continue

            seen_ids.add(page_id)

            page_name = page.get("name", "Facebook Page")
            page_token = page.get("access_token", user_token)

            facebook_saved = save_connected_social_account(
                user=request.user,
                platform="facebook",
                external_account_id=page_id,
                defaults={
                    "account_name": page_name,
                    "access_token": page_token,
                    "token_expires_at": expires_at,
                    "status": "connected",
                    "connected_at": timezone.now(),
                },
            )

            if facebook_saved:
                connected_count += 1
            else:
                skipped_count += 1

            ig_account = page.get("instagram_business_account")

            if ig_account and ig_account.get("id"):
                ig_id = ig_account["id"]

                ig_username = (
                    ig_account.get("username")
                    or ig_account.get("name")
                    or "Instagram Account"
                )

                instagram_saved = save_connected_social_account(
                    user=request.user,
                    platform="instagram",
                    external_account_id=ig_id,
                    defaults={
                        "account_name": (
                            f"@{ig_username}"
                            if not ig_username.startswith("@")
                            else ig_username
                        ),
                        "access_token": page_token,
                        "token_expires_at": expires_at,
                        "status": "connected",
                        "connected_at": timezone.now(),
                    },
                )

                if instagram_saved:
                    connected_count += 1
                else:
                    skipped_count += 1

        if connected_count:
            messages.success(
                request,
                f"Successfully connected {connected_count} Meta account(s)."
            )

        if skipped_count:
            messages.warning(
                request,
                f"{skipped_count} account(s) could not be added because your account limit was reached."
            )

        if not connected_count and not skipped_count:
            err_msg = pages_json.get("error", {}).get(
                "message",
                "No Facebook Pages or Instagram Business accounts were returned."
            )

            messages.warning(
                request,
                f"Connected to Facebook, but no Pages found: {err_msg}"
            )

    except (requests.RequestException, ValueError):
        messages.error(
            request,
            "Unable to complete the Meta connection."
        )

    return redirect("social_accounts")


@login_required
def tiktok_oauth_start(request):
    if has_active_subscription(request.user):
        limit = get_account_limit(request.user)
    else:
        plan = SubscriptionPlan.objects.filter(
            code="START",
            active=True
        ).first()
        limit = plan.account_limit if plan else 0

    if SocialAccount.objects.filter(owner=request.user).count() >= limit:
        messages.warning(
            request,
            f"Your social account limit ({limit}) has been reached. Please upgrade your plan or remove an existing account."
        )
        return redirect("social_accounts")

    if not settings.TIKTOK_CLIENT_KEY or not settings.TIKTOK_CLIENT_SECRET:
        messages.error(
            request,
            "TikTok credentials are not configured yet."
        )
        return redirect("social_accounts")

    state = secrets.token_urlsafe(24)
    request.session["tiktok_oauth_state"] = state

    params = {
        "client_key": settings.TIKTOK_CLIENT_KEY,
        "redirect_uri": settings.TIKTOK_REDIRECT_URI,
        "state": state,
        "scope": "user.info.basic",
        "response_type": "code",
    }

    auth_url = (
        "https://www.tiktok.com/v2/auth/authorize/?"
        + urlencode(params)
    )

    return redirect(auth_url)

@login_required
def tiktok_oauth_callback(request):
    error = request.GET.get("error")

    if error:
        error_desc = request.GET.get(
            "error_description",
            "Authorization cancelled."
        )

        messages.error(
            request,
            f"TikTok authorization failed: {error_desc}"
        )

        return redirect("social_accounts")

    code = request.GET.get("code")
    state = request.GET.get("state")
    saved_state = request.session.pop("tiktok_oauth_state", None)

    if not code or not state or state != saved_state:
        messages.error(
            request,
            "Invalid TikTok OAuth state. Please try connecting again."
        )

        return redirect("social_accounts")

    try:
        token_resp = requests.post(
            "https://open.tiktokapis.com/v2/oauth/token/",
            headers={
                "Content-Type": "application/x-www-form-urlencoded"
            },
            data={
                "client_key": settings.TIKTOK_CLIENT_KEY,
                "client_secret": settings.TIKTOK_CLIENT_SECRET,
                "code": code,
                "grant_type": "authorization_code",
                "redirect_uri": settings.TIKTOK_REDIRECT_URI,
            },
            timeout=15,
        )

        token_data = token_resp.json()
        access_token = token_data.get("access_token")
        open_id = token_data.get("open_id")

        if not access_token or not open_id:
            err_msg = (
                token_data.get("error_description")
                or token_data.get("message")
                or "Could not obtain TikTok token."
            )

            messages.error(request, f"TikTok error: {err_msg}")

            return redirect("social_accounts")

        expires_in = token_data.get("expires_in")

        expires_at = (
            timezone.now() + timedelta(seconds=int(expires_in))
            if expires_in
            else timezone.now() + timedelta(days=1)
        )

        account_name = "TikTok Account"

        user_resp = requests.get(
            "https://open.tiktokapis.com/v2/user/info/",
            params={
                "fields": "open_id,display_name"
            },
            headers={
                "Authorization": f"Bearer {access_token}"
            },
            timeout=15,
        )

        user_json = user_resp.json()

        display_name = user_json.get(
            "data", {}
        ).get(
            "user", {}
        ).get("display_name")

        if display_name:
            account_name = display_name

        account_saved = save_connected_social_account(
            user=request.user,
            platform="tiktok",
            external_account_id=open_id,
            defaults={
                "account_name": account_name,
                "access_token": access_token,
                "token_expires_at": expires_at,
                "status": "connected",
                "connected_at": timezone.now(),
            },
        )

        if not account_saved:
            messages.warning(
                request,
                "Your social account limit has been reached."
            )

            return redirect("social_accounts")

        messages.success(
            request,
            f"Successfully connected TikTok account: {account_name}"
        )

    except (requests.RequestException, ValueError):
        messages.error(
            request,
            "Unable to complete the TikTok connection."
        )

    return redirect("social_accounts")


@login_required
def social_account_create(request):
    messages.info(
        request,
        "Please connect your account using the official Meta or TikTok buttons."
    )

    return redirect("social_accounts")


@login_required
@require_POST
def social_account_delete(request, account_id):
    account = get_object_or_404(
        SocialAccount,
        id=account_id,
        owner=request.user
    )

    account.delete()

    messages.success(request, "Social account removed.")

    return redirect("social_accounts")


@login_required
def packages_view(request):
    plans = SubscriptionPlan.objects.filter(
        active=True
    ).order_by("price")

    return render(
        request,
        "core/packages.html",
        {
            **get_sidebar_counts(request.user),
            "plans": plans,
        }
    )


@login_required
@require_POST
def subscribe_view(request, plan_code):
    plan = get_object_or_404(
        SubscriptionPlan,
        code=plan_code,
        active=True
    )

    account_count = SocialAccount.objects.filter(
        owner=request.user
    ).count()

    if account_count > plan.account_limit:
        messages.error(
            request,
            f"Your account count exceeds the {plan.name} plan limit."
        )

        return redirect("packages")

    invoice = create_subscription_invoice(
        request.user,
        plan.code
    )

    messages.info(
        request,
        "Invoice created. Complete payment to activate your subscription."
    )

    return redirect(
        "invoice_detail",
        invoice_id=invoice.id
    )


@login_required
def billing_view(request):
    payments = PaymentRecord.objects.filter(
        user=request.user
    )

    invoices = Invoice.objects.filter(
        user=request.user
    )

    return render(
        request,
        "core/billing.html",
        {
            **get_sidebar_counts(request.user),
            "payments": payments,
            "invoices": invoices,
        }
    )


@login_required
def invoices_view(request):
    invoices = Invoice.objects.filter(
        user=request.user
    ).select_related("payment")

    return render(
        request,
        "core/invoices.html",
        {
            **get_sidebar_counts(request.user),
            "invoices": invoices,
        }
    )


@login_required
def invoice_detail(request, invoice_id):
    invoice = get_object_or_404(
        Invoice,
        id=invoice_id,
        user=request.user
    )

    return render(
        request,
        "core/invoice_detail.html",
        {
            **get_sidebar_counts(request.user),
            "invoice": invoice,
        }
    )


@login_required
def invoice_pdf_view(request, invoice_id):
    invoice = get_object_or_404(
        Invoice,
        id=invoice_id,
        user=request.user
    )

    payment = getattr(invoice, "payment", None)

    is_paid = (
        invoice.status == "paid"
        and payment is not None
        and payment.status == "paid"
    )

    currency = getattr(invoice, "currency", "USD")

    context = {
        "client_name": (
            request.user.get_full_name()
            or request.user.username
        ),
        "account_id": f"PHY-{request.user.id:06d}",
        "payment_date": (
            invoice.paid_date.strftime("%d.%m.%Y, %H:%M")
            if is_paid and invoice.paid_date
            else "—"
        ),
        "payment_method": (
            getattr(payment, "provider", "—")
            if is_paid
            else "—"
        ),
        "reference_number": invoice.invoice_number,
        "transaction_id": (
            getattr(payment, "provider_reference", "") or "—"
            if is_paid
            else "—"
        ),
        "product_type": invoice.plan_name,
        "is_paid": is_paid,
        "total_amount": f"{invoice.amount} {currency}",
    }

    template = get_template("core/invoice_pdf.html")
    html = template.render(context)

    result = BytesIO()

    pdf = pisa.pisaDocument(
        BytesIO(html.encode("UTF-8")),
        result
    )

    if not pdf.err:
        response = HttpResponse(
            result.getvalue(),
            content_type="application/pdf"
        )

        response["Content-Disposition"] = (
            f'attachment; filename="{invoice.invoice_number}.pdf"'
        )

        return response

    return HttpResponse(
        "Error generating PDF",
        status=500
    )

@login_required
def analytics_view(request):
    campaigns = Campaign.objects.filter(owner=request.user)

    totals = campaigns.aggregate(
        impressions=Sum("impressions"),
        reach=Sum("reach"),
        likes=Sum("likes"),
        comments=Sum("comments"),
        shares=Sum("shares"),
        clicks=Sum("clicks"),
        spend=Sum("spend"),
    )

    for key in totals:
        totals[key] = totals[key] or 0

    return render(
        request,
        "core/analytics.html",
        {
            **get_sidebar_counts(request.user),
            "campaigns": campaigns,
            "totals": totals,
        }
    )


@login_required
def settings_view(request):
    profile = request.user.profile

    form = ProfileForm(
        request.POST or None,
        instance=profile
    )

    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Settings saved.")
        return redirect("settings")

    return render(
        request,
        "core/settings.html",
        {
            **get_sidebar_counts(request.user),
            "form": form,
            "profile": profile,
        }
    )


@login_required
def calendar_view(request):
    campaigns = Campaign.objects.filter(
        owner=request.user
    ).select_related("client")

    return render(
        request,
        "core/calendar.html",
        {
            **get_sidebar_counts(request.user),
            "campaigns": campaigns,
        }
    )


@login_required
def team_view(request):
    teams = Team.objects.filter(
        owner=request.user
    ).prefetch_related("members")

    if request.method == "POST":
        if not has_active_subscription(request.user):
            messages.error(
                request,
                "An active subscription is required."
            )
            return redirect("packages")

        profile = request.user.profile

        plan = SubscriptionPlan.objects.filter(
            code=profile.plan,
            active=True,
            team_management=True
        ).first()

        if not plan or profile.plan != "AGENCY":
            messages.error(
                request,
                "Team management requires an AGENCY subscription."
            )
            return redirect("packages")

        name = request.POST.get("name", "").strip()

        if name:
            Team.objects.create(
                owner=request.user,
                name=name
            )

            messages.success(request, "Team created.")
            return redirect("team")

        messages.error(request, "Please enter a team name.")

    return render(
        request,
        "core/team.html",
        {
            **get_sidebar_counts(request.user),
            "teams": teams,
        }
    )


@login_required
def reports_view(request):
    campaigns = Campaign.objects.filter(
        owner=request.user
    ).select_related("client")

    return render(
        request,
        "core/reports.html",
        {
            **get_sidebar_counts(request.user),
            "campaigns": campaigns,
        }
    )


@login_required
def notifications_view(request):
    notifications = Notification.objects.filter(
        user=request.user
    )

    return render(
        request,
        "core/notifications.html",
        {
            **get_sidebar_counts(request.user),
            "notifications": notifications,
        }
    )


@login_required
@require_POST
def notification_read(request, notification_id):
    notification = get_object_or_404(
        Notification,
        id=notification_id,
        user=request.user
    )

    notification.is_read = True
    notification.save(update_fields=["is_read"])

    return redirect("notifications")


@login_required
@admin_required
def admin_dashboard(request):
    users = User.objects.all()

    profiles = Profile.objects.all()

    payments = PaymentRecord.objects.filter(
        status="paid"
    )

    revenue = payments.aggregate(
        total=Sum("amount")
    )["total"] or Decimal("0")

    context = {
        "total_users": users.count(),
        "active_users": users.filter(is_active=True).count(),
        "suspended_users": users.filter(is_active=False).count(),
        "total_campaigns": Campaign.objects.count(),
        "total_social_accounts": SocialAccount.objects.count(),
        "total_invoices": Invoice.objects.count(),
        "start_users": profiles.filter(plan="START").count(),
        "pro_users": profiles.filter(plan="PRO").count(),
        "agency_users": profiles.filter(plan="AGENCY").count(),
        "revenue": revenue,
        "recent_payments": PaymentRecord.objects.select_related(
            "user"
        )[:10],
    }

    return render(
        request,
        "core/admin_dashboard.html",
        context
    )


@login_required
@admin_required
def admin_users(request):
    users = User.objects.select_related(
        "profile"
    ).order_by("-date_joined")

    return render(
        request,
        "core/admin_users.html",
        {"users": users}
    )


@login_required
@admin_required
@require_POST
def admin_change_user_status(request, user_id):
    user = get_object_or_404(User, id=user_id)

    if user.is_superuser:
        messages.error(
            request,
            "Superuser status cannot be changed here."
        )
        return redirect("admin_users")

    user.is_active = not user.is_active
    user.save(update_fields=["is_active"])

    messages.success(request, "User status updated.")

    return redirect("admin_users")


@login_required
@admin_required
def admin_plans(request):
    plans = SubscriptionPlan.objects.all().order_by("price")

    return render(
        request,
        "core/admin_plans.html",
        {"plans": plans}
    )


@login_required
@admin_required
def admin_plan_edit(request, plan_id):
    plan = get_object_or_404(
        SubscriptionPlan,
        id=plan_id
    )

    if request.method == "POST":
        try:
            price = Decimal(
                request.POST.get("price", "0")
            )

            limit = int(
                request.POST.get("account_limit", "0")
            )

            if not price.is_finite() or price < 0 or limit < 1:
                raise ValueError

            plan.price = price
            plan.account_limit = limit

            plan.team_management = (
                request.POST.get("team_management") == "on"
            )

            plan.active = (
                request.POST.get("active") == "on"
            )

            plan.save()

            messages.success(request, "Plan updated.")
            return redirect("admin_plans")

        except (ValueError, TypeError, ArithmeticError):
            messages.error(
                request,
                "Please enter valid plan values."
            )

    return render(
        request,
        "core/admin_plan_edit.html",
        {"plan": plan}
    )


@login_required
@require_POST
def delete_my_account(request):
    user = request.user

    if user.is_superuser:
        messages.error(
            request,
            "Admin account cannot be deleted here."
        )
        return redirect("settings")

    user.delete()

    messages.success(
        request,
        "Your account has been deleted."
    )

    return redirect("landing")


@login_required
@require_POST
def invoice_pay_view(request, invoice_id):
    invoice = get_object_or_404(
        Invoice,
        id=invoice_id,
        user=request.user
    )

    if invoice.status != "paid":
        messages.info(
            request,
            "Online payments are not available yet."
        )

    return redirect(
        "invoice_detail",
        invoice_id=invoice.id
    )


@login_required
def promote_posts_view(request):
    if request.method == "POST":
        if not has_active_subscription(request.user):
            messages.warning(
                request,
                "An active subscription is required to launch promotions."
            )
            return redirect("packages")

        messages.info(
            request,
            "Ad launching is temporarily unavailable."
        )

        return redirect("promote_posts")

    ig_account = SocialAccount.objects.filter(
        owner=request.user,
        platform="instagram",
        status="connected"
    ).first()

    fb_account = SocialAccount.objects.filter(
        owner=request.user,
        platform="facebook",
        status="connected"
    ).first()

    posts_list = []

    if (
        ig_account
        and ig_account.external_account_id
        and ig_account.access_token
    ):
        try:
            media_resp = requests.get(
                f"https://graph.facebook.com/v21.0/{ig_account.external_account_id}/media",
                params={
                    "fields": "id,caption,media_type,media_url,thumbnail_url,timestamp,like_count",
                    "limit": 6,
                    "access_token": ig_account.access_token,
                },
                timeout=10,
            )

            media_resp.raise_for_status()

            media_items = media_resp.json().get(
                "data", []
            )

            for item in media_items:
                img_url = (
                    item.get("thumbnail_url")
                    or item.get("media_url")
                )

                if not img_url:
                    continue

                caption_text = (
                    item.get("caption")
                    or "Instagram Post"
                )

                raw_date = item.get(
                    "timestamp", ""
                )[:10]

                posts_list.append({
                    "id": item.get("id"),
                    "title": caption_text[:36] + (
                        "..." if len(caption_text) > 36 else ""
                    ),
                    "caption": caption_text,
                    "date": raw_date,
                    "likes": item.get("like_count", 0),
                    "image": img_url,
                })

        except (requests.RequestException, ValueError):
            messages.warning(
                request,
                "Unable to load Instagram posts."
            )

    return render(
        request,
        "core/promote_posts.html",
        {
            **get_sidebar_counts(request.user),
            "posts": posts_list,
            "ig_account": ig_account,
        }
    )
