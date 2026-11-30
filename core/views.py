
from datetime import timedelta
from decimal import Decimal

from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.db.models import Sum, Count
from django.shortcuts import (
    render,
    redirect,
    get_object_or_404,
)
from django.utils import timezone
from django.views.decorators.http import require_POST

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


def landing(request):
    if request.user.is_authenticated:
        return redirect("dashboard")

    plans = SubscriptionPlan.objects.filter(active=True).order_by("price")

    return render(request, "core/landing.html", {"plans": plans})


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

        user = authenticate(
            request,
            username=form.cleaned_data["username"],
            password=form.cleaned_data["password"],
        )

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
    if request.user.is_superuser:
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
        "profile": request.user.profile,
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
        }
    )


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

        account = SocialAccount.objects.create(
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
