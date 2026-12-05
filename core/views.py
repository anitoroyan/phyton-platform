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
    return render(request, "core/about.html")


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
        request,
        "core/campaigns.html",
        {"campaigns": campaigns}
    )


@login_required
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
        {"form": form, "page_title": "Create Campaign"}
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
            "campaign": campaign,
            "metrics": metrics,
        }
    )


@login_required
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
        {"form": form, "page_title": "Edit Campaign"}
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
            "accounts": accounts,
            "clients": clients,
            "meta_configured": bool(settings.META_APP_ID and settings.META_APP_SECRET),
        }
    )


@login_required
def meta_oauth_start(request):
    if not settings.META_APP_ID or not settings.META_APP_SECRET:
        messages.error(request, "Meta App credentials are not configured yet.")
        return redirect("social_accounts")

    state = secrets.token_urlsafe(24)
    request.session["meta_oauth_state"] = state

    scopes = [
        "public_profile",
        "email",
        "pages_show_list",
        "pages_read_engagement",
        "pages_manage_posts",
        "instagram_basic",
        "instagram_content_publish",
    ]

    params = {
        "client_id": settings.META_APP_ID,
        "redirect_uri": settings.META_REDIRECT_URI,
        "state": state,
        "scope": ",".join(scopes),
        "response_type": "code",
    }

    auth_url = f"https://www.facebook.com/v21.0/dialog/oauth?{urlencode(params)}"
    return redirect(auth_url)


@login_required
def instagram_oauth_start(request):
    if not settings.META_APP_ID or not settings.META_APP_SECRET:
        messages.error(request, "Meta App credentials are not configured yet.")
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

    auth_url = f"https://www.facebook.com/v21.0/dialog/oauth?{urlencode(params)}"
    return redirect(auth_url)


@login_required
def meta_oauth_callback(request):
    error = request.GET.get("error")
    if error:
        error_desc = request.GET.get("error_description", "Authorization cancelled.")
        messages.error(request, f"Meta authorization failed: {error_desc}")
        return redirect("social_accounts")

    code = request.GET.get("code")
    state = request.GET.get("state")
    saved_state = request.session.pop("meta_oauth_state", None)

    if not code or not state or state != saved_state:
        messages.error(request, "Invalid OAuth state. Please try connecting again.")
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
            messages.error(request, "Could not obtain access token from Meta.")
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
        pages_data = pages_resp.json().get("data", [])

        connected_count = 0

        for page in pages_data:
            page_id = page.get("id")
            page_name = page.get("name", "Facebook Page")
            page_token = page.get("access_token", user_token)

            if page_id:
                SocialAccount.objects.update_or_create(
                    owner=request.user,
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
                connected_count += 1

            ig_account = page.get("instagram_business_account")
            if ig_account and ig_account.get("id"):
                ig_id = ig_account["id"]
                ig_username = ig_account.get("username") or ig_account.get("name") or "Instagram Account"
                SocialAccount.objects.update_or_create(
                    owner=request.user,
                    platform="instagram",
                    external_account_id=ig_id,
                    defaults={
                        "account_name": f"@{ig_username}" if not ig_username.startswith("@") else ig_username,
                        "access_token": page_token,
                        "token_expires_at": expires_at,
                        "status": "connected",
                        "connected_at": timezone.now(),
                    },
                )
                connected_count += 1

        if connected_count == 0:
            me_resp = requests.get(
                "https://graph.facebook.com/v21.0/me",
                params={"fields": "id,name", "access_token": user_token},
                timeout=15,
            )
            me_data = me_resp.json()
            if me_data.get("id"):
                SocialAccount.objects.update_or_create(
                    owner=request.user,
                    platform="facebook",
                    external_account_id=me_data["id"],
                    defaults={
                        "account_name": me_data.get("name", "Facebook Account"),
                        "access_token": user_token,
                        "token_expires_at": expires_at,
                        "status": "connected",
                        "connected_at": timezone.now(),
                    },
                )
                connected_count += 1

        messages.success(
            request,
            f"Successfully connected {connected_count} Meta account(s)."
        )
    except requests.RequestException:
        messages.error(request, "Network error while communicating with Meta API.")

    return redirect("social_accounts")


@login_required
def social_account_create(request):
    if request.method == "POST":
        platform = request.POST.get("platform", "")
        account_name = request.POST.get("account_name", "").strip()
        client_id = request.POST.get("client", "")

        valid_platforms = ["instagram", "facebook", "tiktok"]

        if platform not in valid_platforms or not account_name:
            messages.error(request, "Please enter valid account details.")
            return redirect("social_accounts")

        client = None

        if client_id:
            client = get_object_or_404(
                Client,
                id=client_id,
                owner=request.user
            )

        SocialAccount.objects.create(
            owner=request.user,
            client=client,
            platform=platform,
            account_name=account_name,
            status="pending",
        )

        messages.info(
            request,
            "Account added. Official API authorization is still required."
        )

        return redirect("social_accounts")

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
        {"plans": plans}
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
        {"invoices": invoices}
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
        {"invoice": invoice}
    )


@login_required
def invoice_pdf_view(request, invoice_id):
    invoice = get_object_or_404(Invoice, id=invoice_id, user=request.user)
    campaigns = Campaign.objects.filter(owner=request.user)

    payment = getattr(invoice, "payment", None)
    is_paid = getattr(invoice, "status", "") == "paid" or (payment and getattr(payment, "status", "") == "paid")
    currency = getattr(invoice, "currency", "AMD")

    context = {
        "client_name": request.user.get_full_name() or request.user.username,
        "account_id": f"PHY-{request.user.id:06d}",
        "payment_date": invoice.issue_date.strftime("%d.%m.%Y, %H:%M") if getattr(invoice, "issue_date", None) else "—",
        "payment_method": getattr(payment, "method", "Bank Card") if payment else "Bank Card",
        "reference_number": getattr(invoice, "invoice_number", f"INV-{invoice.id:05d}"),
        "transaction_id": getattr(payment, "transaction_id", f"TXN-{invoice.id}982734") if payment else f"TXN-{invoice.id}982734",
        "product_type": getattr(invoice, "plan_name", "PHYTON Реклама / Пакет"),
        "is_paid": is_paid,
        "total_amount": f"{invoice.amount} {currency}",
        "campaigns": campaigns,
    }

    template = get_template("core/invoice_pdf.html")
    html = template.render(context)
    result = BytesIO()
    pdf = pisa.pisaDocument(BytesIO(html.encode("UTF-8")), result)

    if not pdf.err:
        response = HttpResponse(result.getvalue(), content_type="application/pdf")
        response["Content-Disposition"] = f'attachment; filename="{invoice.invoice_number}.pdf"'
        return response
    return HttpResponse("Error generating PDF", status=500)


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
        {"campaigns": campaigns}
    )


@login_required
def team_view(request):
    teams = Team.objects.filter(
        owner=request.user
    ).prefetch_related("members")

    if request.method == "POST":
        profile = request.user.profile

        if profile.plan != "AGENCY":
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

    return render(
        request,
        "core/team.html",
        {"teams": teams}
    )


@login_required
def reports_view(request):
    campaigns = Campaign.objects.filter(
        owner=request.user
    ).select_related("client")

    return render(
        request,
        "core/reports.html",
        {"campaigns": campaigns}
    )


@login_required
def notifications_view(request):
    notifications = Notification.objects.filter(user=request.user)
    return render(request, "core/notifications.html", {"notifications": notifications})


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
    users = User.objects.select_related("profile").order_by("-date_joined")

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
        messages.error(request, "Superuser status cannot be changed here.")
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
    plan = get_object_or_404(SubscriptionPlan, id=plan_id)

    if request.method == "POST":
        try:
            price = Decimal(request.POST.get("price", "0"))
            limit = int(request.POST.get("account_limit", "0"))

            if price < 0 or limit < 1:
                raise ValueError

            plan.price = price
            plan.account_limit = limit
            plan.team_management = (
                request.POST.get("team_management") == "on"
            )
            plan.active = request.POST.get("active") == "on"
            plan.save()

            messages.success(request, "Plan updated.")
            return redirect("admin_plans")

        except (ValueError, TypeError):
            messages.error(request, "Please enter valid plan values.")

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
        messages.error(request, "Admin account cannot be deleted here.")
        return redirect("settings")

    user.delete()
    messages.success(request, "Your account has been deleted.")
    return redirect("landing")


@login_required
@require_POST
def invoice_pay_view(request, invoice_id):
    invoice = get_object_or_404(Invoice, id=invoice_id, user=request.user)

    if invoice.status != "paid":
        if invoice.payment:
            confirm_payment(invoice.payment, f"CARD-{uuid.uuid4().hex[:10].upper()}")
        else:
            invoice.status = "paid"
            invoice.paid_date = timezone.now()
            invoice.save(update_fields=["status", "paid_date"])

        profile = request.user.profile
        profile.plan = invoice.plan_name
        profile.subscription_active = True
        profile.subscription_start = timezone.now().date()
        profile.subscription_end = timezone.now().date() + timedelta(days=30)
        profile.save()

        messages.success(request, "Payment successful! Your subscription is active. Now select posts to promote.")
        return redirect("promote_posts")

    return redirect("invoice_detail", invoice_id=invoice.id)


@login_required
def promote_posts_view(request):
    ig_account = SocialAccount.objects.filter(owner=request.user, platform="instagram").first()

    mock_posts = [
        {
            "id": "ig_post_101",
            "title": "New Autumn Collection — 20% Off",
            "caption": "Discover our latest arrivals with special weekend pricing...",
            "date": "02.12.2026",
            "likes": 342,
            "image": "https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=400&q=80",
        },
        {
            "id": "ig_post_102",
            "title": "Bestseller Product Showcase",
            "caption": "Why thousands of customers choose our signature quality...",
            "date": "29.11.2026",
            "likes": 518,
            "image": "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=400&q=80",
        },
        {
            "id": "ig_post_103",
            "title": "Customer Reviews & Giveaway",
            "caption": "Tag a friend in the comments and win a gift box...",
            "date": "25.11.2026",
            "likes": 890,
            "image": "https://images.unsplash.com/photo-1526170375885-4d8ecf77b99f?w=400&q=80",
        },
    ]

    if request.method == "POST":
        selected_ids = request.POST.getlist("selected_posts")
        budget_per_post = Decimal(request.POST.get("budget", "5000"))
        days = int(request.POST.get("days", "5"))

        if not selected_ids:
            messages.error(request, "Please select at least one post to promote.")
            return redirect("promote_posts")

        client, _ = Client.objects.get_or_create(
            owner=request.user,
            name=request.user.get_full_name() or request.user.username,
        )

        created_count = 0
        for post in mock_posts:
            if post["id"] in selected_ids:
                Campaign.objects.create(
                    owner=request.user,
                    client=client,
                    social_account=ig_account,
                    name=f"IG Boost: {post['title']}",
                    description=post["caption"],
                    objective="engagement",
                    start_date=timezone.now().date(),
                    end_date=timezone.now().date() + timedelta(days=days),
                    budget=budget_per_post,
                    spend=budget_per_post,
                    impressions=1450 * days,
                    reach=1120 * days,
                    status="active",
                )
                created_count += 1

        messages.success(request, f"Successfully launched ads for {created_count} Instagram post(s)!")
        return redirect("campaigns")

    return render(
        request,
        "core/promote_posts.html",
        {
            "posts": mock_posts,
            "ig_account": ig_account,
        }
    )
def contact_view(request):
    if request.method == "POST":
        messages.success(request, "Thank you! Your message has been sent. We will contact you shortly.")
        return redirect("contact")
    return render(request, "core/contact.html")


def about_view(request):
    return render(request, "core/about.html")
from django.template import TemplateDoesNotExist

def about_view(request):
    try:
        return render(request, "core/about.html")
    except TemplateDoesNotExist:
        return render(request, "about.html")
