from decimal import Decimal

from django.core.exceptions import ValidationError
from django.db import transaction

from .models import (
    Invoice,
    PaymentRecord,
    SubscriptionPlan,
)


# SUBSCRIPTION INVOICE

@transaction.atomic
def create_subscription_invoice(user, plan_code):
    plan = SubscriptionPlan.objects.get(
        code=plan_code,
        active=True
    )

    if not plan.price.is_finite() or plan.price < 0:
        raise ValidationError("Invalid subscription price.")

    currency = plan.currency.strip().upper()

    if currency not in ("USD", "AMD", "EUR"):
        raise ValidationError("Invalid subscription currency.")

    payment = PaymentRecord.objects.create(
        user=user,
        amount=plan.price,
        currency=currency,
        description=f"{plan.name} subscription",
        status="pending",
        provider="pending_integration",
    )

    invoice = Invoice.objects.create(
        user=user,
        payment=payment,
        description=f"PHYTON {plan.name} subscription",
        plan_name=plan.name,
        amount=plan.price,
        currency=currency,
        status="pending",
    )

    return invoice


# PAYMENT CONFIRMATION

@transaction.atomic
def confirm_payment(payment, provider_reference):
    payment = PaymentRecord.objects.select_for_update().get(
        pk=payment.pk
    )

    if payment.status == "paid":
        return payment

    raise ValidationError(
        "Online payment confirmation is not available yet."
    )


# CAMPAIGN ANALYTICS

def calculate_campaign_metrics(campaign):
    interactions = (
        campaign.likes
        + campaign.comments
        + campaign.shares
    )

    engagement_rate = Decimal("0")
    click_through_rate = Decimal("0")
    cost_per_click = Decimal("0")
    cost_per_mille = Decimal("0")

    if campaign.reach > 0:
        engagement_rate = (
            Decimal(interactions)
            / Decimal(campaign.reach)
            * Decimal("100")
        )

    if campaign.impressions > 0:
        click_through_rate = (
            Decimal(campaign.clicks)
            / Decimal(campaign.impressions)
            * Decimal("100")
        )

        cost_per_mille = (
            campaign.spend
            / Decimal(campaign.impressions)
            * Decimal("1000")
        )

    if campaign.clicks > 0:
        cost_per_click = (
            campaign.spend
            / Decimal(campaign.clicks)
        )

    return {
        "impressions": campaign.impressions,
        "reach": campaign.reach,
        "likes": campaign.likes,
        "comments": campaign.comments,
        "shares": campaign.shares,
        "clicks": campaign.clicks,
        "spend": campaign.spend,
        "interactions": interactions,
        "engagement_rate": round(engagement_rate, 2),
        "ctr": round(click_through_rate, 2),
        "cpc": round(cost_per_click, 2),
        "cpm": round(cost_per_mille, 2),
    }
