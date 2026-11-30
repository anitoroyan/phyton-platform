
from rest_framework import serializers

from .models import (
    Client,
    Campaign,
    SocialAccount,
    Invoice,
)


class ClientSerializer(serializers.ModelSerializer):
    class Meta:
        model = Client
        fields = [
            "id",
            "name",
            "company_name",
            "email",
            "phone",
            "website",
            "notes",
            "active",
            "created_at",
        ]
        read_only_fields = ["id", "created_at"]


class CampaignSerializer(serializers.ModelSerializer):
    client_name = serializers.CharField(
        source="client.name",
        read_only=True
    )

    class Meta:
        model = Campaign
        fields = [
            "id",
            "client",
            "client_name",
            "social_account",
            "name",
            "description",
            "objective",
            "start_date",
            "end_date",
            "duration_days",
            "budget",
            "currency",
            "status",
            "impressions",
            "reach",
            "likes",
            "comments",
            "shares",
            "clicks",
            "spend",
            "created_at",
        ]
        read_only_fields = [
            "id",
            "duration_days",
            "impressions",
            "reach",
            "likes",
            "comments",
            "shares",
            "clicks",
            "spend",
            "created_at",
        ]

    def validate_client(self, client):
        if client.owner_id != self.context["request"].user.id:
            raise serializers.ValidationError("Invalid client.")
        return client

    def validate_social_account(self, account):
        if account and account.owner_id != self.context["request"].user.id:
            raise serializers.ValidationError("Invalid social account.")
        return account

    def validate(self, data):
        start = data.get("start_date", getattr(self.instance, "start_date", None))
        end = data.get("end_date", getattr(self.instance, "end_date", None))

        if start and end and end < start:
            raise serializers.ValidationError(
                {"end_date": "End date cannot be before start date."}
            )

        return data


class SocialAccountSerializer(serializers.ModelSerializer):
    class Meta:
        model = SocialAccount
        fields = [
            "id",
            "client",
            "platform",
            "account_name",
            "external_account_id",
            "status",
            "connected_at",
            "created_at",
        ]
        read_only_fields = [
            "id",
            "external_account_id",
            "status",
            "connected_at",
            "created_at",
        ]

    def validate_client(self, client):
        if client and client.owner_id != self.context["request"].user.id:
            raise serializers.ValidationError("Invalid client.")
        return client


class InvoiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Invoice
        fields = [
            "id",
            "invoice_number",
            "description",
            "plan_name",
            "amount",
            "currency",
            "status",
            "issue_date",
            "due_date",
            "paid_date",
        ]
        read_only_fields = fields
