
from decimal import Decimal

from django.db import transaction
from django.utils import timezone

from .models import (
    Invoice,
    PaymentRecord,
    SubscriptionPlan,
)


@transaction.atomic
def create_subscription_invoice(user, plan_code):
    plan = SubscriptionPlan.objects.get(
        code=plan_code,
        active=True
    )

    payment = PaymentRecord.objects.create(
        user=user,
        amount=plan.price,
        currency=plan.currency,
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
        currency=plan.currency,
        status="pending",
    )

    return invoice


@transaction.atomic
def confirm_payment(payment, provider_reference):
    if payment.status == "paid":
        return payment

    payment.status = "paid"
    payment.provider_reference = provider_reference
    payment.paid_at = timezone.now()
    payment.save(
        update_fields=[
            "status",
            "provider_reference",
            "paid_at",
        ]
    )

    invoice = getattr(payment, "invoice", None)

    if invoice:
        invoice.status = "paid"
        invoice.paid_date = timezone.now()
        invoice.save(update_fields=["status", "paid_date"])

    return payment


def calculate_campaign_metrics(campaign):
    interactions = (
        campaign.likes
        + campaign.comments
        + campaign.shares
    )

    engagement_rate = Decimal("0")

    if campaign.reach:
        engagement_rate = (
            Decimal(interactions)
            / Decimal(campaign.reach)
            * Decimal("100")
        )

    return {
        "impressions": campaign.impressions,
        "reach": campaign.reach,
        "likes": campaign.likes,
        "comments": campaign.comments,
        "shares": campaign.shares,
        "clicks": campaign.clicks,
        "spend": campaign.spend,
        "engagement_rate": round(engagement_rate, 2),
    }
