from django.urls import path
from . import views

urlpatterns = [
    path("support/", views.inbox, name="support"),
    path("support/refund/", views.refund_chat, name="support_refund"),
    path("support/<int:pk>/", views.detail, name="support_detail"),
    path("support/<int:pk>/attachment/", views.attachment, name="support_attachment"),
    path("platform-admin/support/", views.admin_inbox, name="support_admin"),
    path("platform-admin/support/<int:pk>/", views.admin_detail, name="support_admin_detail"),
]
