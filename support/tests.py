from io import BytesIO
from PIL import Image
from django.contrib.auth import get_user_model
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase
from django.urls import reverse
from .models import Ticket, Reply


class SupportTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        User = get_user_model()
        cls.user = User.objects.create_user(username="customer", password="test-password")
        cls.other = User.objects.create_user(username="other", password="test-password")
        cls.admin = User.objects.create_superuser(username="support-admin", password="test-password")

    def create_ticket(self, attachment=None):
        self.client.force_login(self.user)
        data = {"subject":"Connection problem", "category":"social", "description":"Unable to connect"}
        if attachment is not None:
            data["attachment"] = attachment
        return self.client.post(reverse("support"), data)

    def test_create_and_privacy(self):
        response = self.create_ticket()
        ticket = Ticket.objects.get()
        self.assertRedirects(response, reverse("support_detail", args=[ticket.pk]))
        self.client.force_login(self.other)
        self.assertEqual(self.client.get(reverse("support_detail", args=[ticket.pk])).status_code, 404)
        self.assertEqual(self.client.get(reverse("support_admin")).status_code, 403)
        self.assertEqual(self.client.get(reverse("support_attachment", args=[ticket.pk])).status_code, 404)

    def test_screenshot(self):
        buffer = BytesIO()
        Image.new("RGB", (3,3)).save(buffer, format="PNG")
        self.create_ticket(SimpleUploadedFile("shot.png", buffer.getvalue(), content_type="image/png"))
        ticket = Ticket.objects.get()
        response = self.client.get(reverse("support_attachment", args=[ticket.pk]))
        self.assertEqual(response.content, buffer.getvalue())
        self.assertEqual(response["Cache-Control"], "private, no-store")

    def test_invalid_attachment(self):
        response = self.create_ticket(SimpleUploadedFile("fake.png", b"not an image", content_type="image/png"))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Ticket.objects.count(), 0)

    def test_reply_and_status(self):
        self.create_ticket()
        ticket = Ticket.objects.get()
        self.client.force_login(self.admin)
        response = self.client.post(reverse("support_admin_detail", args=[ticket.pk]), {"status":"resolved", "body":"Fixed"})
        self.assertEqual(response.status_code, 302)
        ticket.refresh_from_db()
        self.assertEqual(ticket.status, "resolved")
        self.assertTrue(Reply.objects.get().is_support)
        self.client.force_login(self.user)
        response = self.client.post(reverse("support_detail", args=[ticket.pk]), {"body":"Still happening"})
        self.assertEqual(response.status_code, 302)
        ticket.refresh_from_db()
        self.assertEqual(ticket.status, "open")
        self.assertEqual(ticket.replies.count(), 2)

    def test_anonymous_redirects(self):
        self.assertEqual(self.client.get(reverse("support")).status_code, 302)
        self.assertEqual(self.client.get(reverse("support_admin")).status_code, 302)

    def test_closed_ticket_rejects_customer_reply(self):
        self.create_ticket()
        ticket = Ticket.objects.get()
        ticket.status = Ticket.Status.CLOSED
        ticket.save()
        response = self.client.post(reverse("support_detail", args=[ticket.pk]), {"body": "Reopen"})
        self.assertEqual(response.status_code, 302)
        self.assertEqual(ticket.replies.count(), 0)

    def test_admin_inbox_renders(self):
        self.create_ticket()
        self.client.force_login(self.admin)
        response = self.client.get(reverse("support_admin"), {"status": "open"})
        self.assertContains(response, "Connection problem")
        response = self.client.get(reverse("support_admin"), {"status": "closed"})
        self.assertNotContains(response, "Connection problem")

    def test_refund_chat_creates_real_ticket(self):
        self.client.force_login(self.user)
        self.assertEqual(self.client.get(reverse("support_refund")).status_code, 200)
        response = self.client.post(reverse("support_refund"), {
            "request_text": "Unused balance and 3 undelivered days",
            "reason": "No advertising campaigns planned",
        })
        ticket = Ticket.objects.get()
        self.assertRedirects(response, reverse("support_detail", args=[ticket.pk]))
        self.assertEqual(ticket.category, "billing")
        self.assertEqual(ticket.owner, self.user)
        self.assertIn("3 undelivered days", ticket.description)
        self.assertIn("No refund has been initiated", ticket.replies.get().body)
