from io import BytesIO

from django import forms
from PIL import Image, UnidentifiedImageError

from .models import Ticket


class TicketForm(forms.ModelForm):
    attachment = forms.FileField(required=False, label="Screenshot (optional)",
        help_text="PNG or JPEG, maximum 2 MB. Do not attach passwords or payment details.",
        widget=forms.ClearableFileInput(attrs={"accept": "image/png,image/jpeg"}))

    class Meta:
        model = Ticket
        fields = ("subject", "category", "description")
        widgets = {"description": forms.Textarea(attrs={"rows": 5})}

    def clean_attachment(self):
        upload = self.cleaned_data.get("attachment")
        if not upload:
            return None
        if upload.size > 2 * 1024 * 1024:
            raise forms.ValidationError("Screenshot must be no larger than 2 MB.")
        data = upload.read()
        try:
            with Image.open(BytesIO(data)) as image:
                if image.format not in ("PNG", "JPEG") or image.width * image.height > 16_000_000:
                    raise ValueError()
                mime = "image/png" if image.format == "PNG" else "image/jpeg"
                image.verify()
        except (UnidentifiedImageError, OSError, ValueError, Image.DecompressionBombError):
            raise forms.ValidationError("Please upload a valid PNG or JPEG screenshot.")
        return data, mime

    def save(self, commit=True):
        ticket = super().save(commit=False)
        attachment = self.cleaned_data.get("attachment")
        if attachment:
            ticket.screenshot, ticket.screenshot_type = attachment
        if commit:
            ticket.save()
        return ticket


class ReplyForm(forms.Form):
    body = forms.CharField(label="Your reply", max_length=5000, widget=forms.Textarea(attrs={"rows": 4}))


class StaffReplyForm(forms.Form):
    status = forms.ChoiceField(choices=Ticket.Status.choices)
    body = forms.CharField(label="Reply to customer (optional)", required=False, max_length=5000,
                           widget=forms.Textarea(attrs={"rows": 4}))


class RefundChatForm(forms.Form):
    request_text = forms.CharField(label="What would you like refunded?", max_length=1000,
        widget=forms.Textarea(attrs={"rows": 3, "placeholder": "Unused balance or undelivered advertising days"}))
    reason = forms.CharField(label="Why are you requesting a refund?", max_length=1000,
        widget=forms.Textarea(attrs={"rows": 3, "placeholder": "Explain the reason for your request"}))
