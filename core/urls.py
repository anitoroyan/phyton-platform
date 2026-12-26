
from django.contrib.auth import views as auth_views
from django.urls import path

from . import views

urlpatterns = [
    path("", views.landing, name="landing"),

    path("privacy-policy/", views.privacy_policy_view, name="privacy_policy"),
    path("terms-of-service/", views.terms_of_service_view, name="terms_of_service"),
    path("data-deletion/", views.data_deletion_view, name="data_deletion"),
    path("contact/", views.contact_view, name="contact"),
    path("about/", views.about_view, name="about"),
    path("register/", views.register_view, name="register"),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),

    # Password Reset
    path(
        "password-reset/",
        auth_views.PasswordResetView.as_view(
            template_name="core/password_reset.html",
            email_template_name="core/password_reset_email.txt",
            subject_template_name="core/password_reset_subject.txt",
        ),
        name="password_reset",
    ),
    path(
        "password-reset/done/",
        auth_views.PasswordResetDoneView.as_view(
            template_name="core/password_reset_done.html"
        ),
        name="password_reset_done",
    ),
    path(
        "reset/<uidb64>/<token>/",
        auth_views.PasswordResetConfirmView.as_view(
            template_name="core/password_reset_confirm.html"
        ),
        name="password_reset_confirm",
    ),
    path(
        "reset/done/",
        auth_views.PasswordResetCompleteView.as_view(
            template_name="core/password_reset_complete.html"
        ),
        name="password_reset_complete",
    ),

    # Dashboard
    path("dashboard/", views.dashboard, name="dashboard"),

    # Demo Workspace
    path("demo-workspace/", views.demo_workspace, name="demo_workspace"),

    # Clients
    path("clients/", views.clients_view, name="clients"),
    path("clients/add/", views.client_create, name="client_create"),
    path("clients/<int:client_id>/", views.client_detail, name="client_detail"),
    path("clients/<int:client_id>/edit/", views.client_edit, name="client_edit"),
    path("clients/<int:client_id>/delete/", views.client_delete, name="client_delete"),

    # Campaigns
    path("campaigns/", views.campaigns_view, name="campaigns"),
    path("campaigns/add/", views.campaign_create, name="campaign_create"),
    path("campaigns/<int:campaign_id>/", views.campaign_detail, name="campaign_detail"),
    path("campaigns/<int:campaign_id>/edit/", views.campaign_edit, name="campaign_edit"),
    path("campaigns/<int:campaign_id>/delete/", views.campaign_delete, name="campaign_delete"),

    # Social Accounts
    path("social-accounts/", views.social_accounts_view, name="social_accounts"),
    path("social-accounts/meta/connect/", views.meta_oauth_start, name="meta_oauth_start"),
    path("social-accounts/instagram/connect/", views.instagram_oauth_start, name="instagram_oauth_start"),
    path("social-accounts/meta/callback/", views.meta_oauth_callback, name="meta_oauth_callback"),
    path("social-accounts/tiktok/connect/", views.tiktok_oauth_start, name="tiktok_oauth_start"),
    path("social-accounts/tiktok/callback/", views.tiktok_oauth_callback, name="tiktok_oauth_callback"),
    path("social-accounts/add/", views.social_account_create, name="social_account_create"),
    path("social-accounts/<int:account_id>/delete/", views.social_account_delete, name="social_account_delete"),

    # Packages
    path("packages/", views.packages_view, name="packages"),
    path("subscribe/<str:plan_code>/", views.subscribe_view, name="subscribe"),

    # Billing
    path("billing/", views.billing_view, name="billing"),
    path("invoices/", views.invoices_view, name="invoices"),
    path("invoices/<int:invoice_id>/", views.invoice_detail, name="invoice_detail"),
    path("invoices/<int:invoice_id>/pdf/", views.invoice_pdf_view, name="invoice_pdf"),
    path("invoices/<int:invoice_id>/pay/", views.invoice_pay_view, name="invoice_pay"),

    # Workspace
    path("promote-posts/", views.promote_posts_view, name="promote_posts"),
    path("analytics/", views.analytics_view, name="analytics"),
    path("calendar/", views.calendar_view, name="calendar"),
    path("reports/", views.reports_view, name="reports"),
    path("team/", views.team_view, name="team"),
    path("settings/", views.settings_view, name="settings"),
    path("settings/delete-account/", views.delete_my_account, name="delete_my_account"),

    # Notifications
    path("notifications/", views.notifications_view, name="notifications"),
    path(
        "notifications/<int:notification_id>/read/",
        views.notification_read,
        name="notification_read"
    ),

    # Platform Admin
    path("platform-admin/", views.admin_dashboard, name="admin_dashboard"),
    path("platform-admin/users/", views.admin_users, name="admin_users"),
    path(
        "platform-admin/users/<int:user_id>/toggle/",
        views.admin_change_user_status,
        name="admin_change_user_status"
    ),
    path("platform-admin/plans/", views.admin_plans, name="admin_plans"),
    path(
        "platform-admin/plans/<int:plan_id>/",
        views.admin_plan_edit,
        name="admin_plan_edit"
    ),
]
