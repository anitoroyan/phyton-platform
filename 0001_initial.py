from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):
    initial = True
    dependencies = [migrations.swappable_dependency(settings.AUTH_USER_MODEL)]
    operations = [
        migrations.CreateModel(name="Ticket", fields=[
            ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
            ("subject", models.CharField(max_length=160)),
            ("category", models.CharField(choices=[("technical", "Technical issue"), ("billing", "Billing & subscription"), ("social", "Social account connection"), ("general", "General question")], max_length=20)),
            ("description", models.TextField(max_length=5000)),
            ("screenshot", models.BinaryField(blank=True, editable=False, null=True)),
            ("screenshot_type", models.CharField(blank=True, editable=False, max_length=20)),
            ("status", models.CharField(choices=[("open", "Open"), ("in_progress", "In progress"), ("resolved", "Resolved"), ("closed", "Closed")], db_index=True, default="open", max_length=20)),
            ("created_at", models.DateTimeField(auto_now_add=True)),
            ("updated_at", models.DateTimeField(auto_now=True)),
            ("owner", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="support_tickets", to=settings.AUTH_USER_MODEL)),
        ], options={"ordering": ["-updated_at", "-pk"]}),
        migrations.CreateModel(name="Reply", fields=[
            ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
            ("body", models.TextField(max_length=5000)),
            ("is_support", models.BooleanField(default=False)),
            ("created_at", models.DateTimeField(auto_now_add=True)),
            ("author", models.ForeignKey(null=True, on_delete=django.db.models.deletion.SET_NULL, to=settings.AUTH_USER_MODEL)),
            ("ticket", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="replies", to="support.ticket")),
        ], options={"ordering": ["created_at", "pk"]}),
    ]
