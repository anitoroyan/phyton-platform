from django.contrib import admin

from .models import (
    Profile,
    SubscriptionPlan,
    Client,
    SocialAccount,
    Campaign,
    PaymentRecord,
    Invoice,
    Team,
    TeamMember,
    Notification,
)


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = (
        "user",
        "role",
        "plan",
        "subscription_active",
    )
    list_filter = ("role", "plan", "subscription_active")
    search_fields = ("user__username", "user__email")


@admin.register(SubscriptionPlan)
class SubscriptionPlanAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "code",
        "price",
        "currency",
        "account_limit",
        "active",
    )
    list_editable = (
        "price",
        "currency",
        "account_limit",
        "active",
    )
    list_filter = ("currency", "active")
    search_fields = ("name", "code")


@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "owner",
        "email",
        "active",
        "created_at",
    )
    search_fields = (
        "name",
        "company_name",
        "owner__username",
    )
    list_filter = ("active",)


@admin.register(SocialAccount)
class SocialAccountAdmin(admin.ModelAdmin):
    list_display = (
        "account_name",
        "platform",
        "owner",
        "status",
    )
    list_filter = ("platform", "status")
    search_fields = ("account_name", "owner__username")
    exclude = ("access_token",)


@admin.register(Campaign)
class CampaignAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "owner",
        "client",
        "status",
        "start_date",
        "end_date",
        "budget",
        "currency",
    )
    list_filter = ("status", "objective", "currency")
    search_fields = (
        "name",
        "client__name",
        "owner__username",
    )


@admin.register(PaymentRecord)
class PaymentRecordAdmin(admin.ModelAdmin):
    list_display = (
        "user",
        "amount",
        "currency",
        "status",
        "provider",
        "created_at",
    )
    list_filter = ("status", "currency", "provider")
    search_fields = (
        "user__username",
        "provider_reference",
    )
    readonly_fields = (
        "created_at",
        "paid_at",
    )


@admin.register(Invoice)
class InvoiceAdmin(admin.ModelAdmin):
    list_display = (
        "invoice_number",
        "user",
        "plan_name",
        "amount",
        "currency",
        "status",
        "issue_date",
    )
    list_filter = ("status", "currency")
    search_fields = (
        "invoice_number",
        "user__username",
        "user__email",
    )
    readonly_fields = (
        "invoice_number",
        "created_at",
    )


@admin.register(Team)
class TeamAdmin(admin.ModelAdmin):
    list_display = ("name", "owner", "created_at")
    search_fields = ("name", "owner__username")


@admin.register(TeamMember)
class TeamMemberAdmin(admin.ModelAdmin):
    list_display = ("team", "user", "role", "joined_at")
    list_filter = ("role",)


@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ("title", "user", "is_read", "created_at")
    list_filter = ("is_read",)
    search_fields = ("title", "user__username")
