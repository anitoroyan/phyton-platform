
from django.urls import path
from rest_framework.routers import DefaultRouter
from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated

from .models import Client, Campaign, SocialAccount, Invoice
from .serializers import (
    ClientSerializer,
    CampaignSerializer,
    SocialAccountSerializer,
    InvoiceSerializer,
)


class OwnedModelViewSet(ModelViewSet):
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)


class ClientViewSet(OwnedModelViewSet):
    serializer_class = ClientSerializer

    def get_queryset(self):
        return Client.objects.filter(owner=self.request.user)


class CampaignViewSet(OwnedModelViewSet):
    serializer_class = CampaignSerializer

    def get_queryset(self):
        return Campaign.objects.filter(
            owner=self.request.user
        ).select_related("client", "social_account")


class SocialAccountViewSet(OwnedModelViewSet):
    serializer_class = SocialAccountSerializer

    def get_queryset(self):
        return SocialAccount.objects.filter(owner=self.request.user)


class InvoiceViewSet(ModelViewSet):
    serializer_class = InvoiceSerializer
    permission_classes = [IsAuthenticated]
    http_method_names = ["get", "head", "options"]

    def get_queryset(self):
        return Invoice.objects.filter(
            user=self.request.user
        )


router = DefaultRouter()
router.register("clients", ClientViewSet, basename="api-clients")
router.register("campaigns", CampaignViewSet, basename="api-campaigns")
router.register("social-accounts", SocialAccountViewSet, basename="api-social-accounts")
router.register("invoices", InvoiceViewSet, basename="api-invoices")

urlpatterns = router.urls
