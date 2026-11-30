
from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

from .models import (
    Client,
    Campaign,
    Profile,
    SocialAccount,
)


class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)
    first_name = forms.CharField(max_length=150, required=False)
    last_name = forms.CharField(max_length=150, required=False)

    class Meta:
        model = User
        fields = [
            "username",
            "first_name",
            "last_name",
            "email",
            "password1",
            "password2",
        ]

    def clean_email(self):
        email = self.cleaned_data["email"].lower()

        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("This email is already registered.")

        return email

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data["email"].lower()
        user.first_name = self.cleaned_data["first_name"]
        user.last_name = self.cleaned_data["last_name"]

        if commit:
            user.save()

        return user


class LoginForm(forms.Form):
    username = forms.CharField(max_length=150)
    password = forms.CharField(widget=forms.PasswordInput)


class ClientForm(forms.ModelForm):
    class Meta:
        model = Client
        fields = [
            "name",
            "company_name",
            "email",
            "phone",
            "website",
            "notes",
            "active",
        ]

        widgets = {
            "notes": forms.Textarea(attrs={"rows": 4}),
        }


class CampaignForm(forms.ModelForm):
    class Meta:
        model = Campaign
        fields = [
            "client",
            "social_account",
            "name",
            "description",
            "objective",
            "start_date",
            "end_date",
            "budget",
            "currency",
            "status",
        ]

        widgets = {
            "start_date": forms.DateInput(attrs={"type": "date"}),
            "end_date": forms.DateInput(attrs={"type": "date"}),
            "description": forms.Textarea(attrs={"rows": 4}),
        }

    def __init__(self, *args, **kwargs):
        self.owner = kwargs.pop("owner", None)
        super().__init__(*args, **kwargs)

        if self.owner:
            self.fields["client"].queryset = Client.objects.filter(
                owner=self.owner
            )

            self.fields["social_account"].queryset = SocialAccount.objects.filter(
                owner=self.owner
            )

    def clean(self):
        cleaned = super().clean()
        start = cleaned.get("start_date")
        end = cleaned.get("end_date")
        client = cleaned.get("client")
        social_account = cleaned.get("social_account")

        if start and end and end < start:
            self.add_error(
                "end_date",
                "End date cannot be before start date."
            )

        if self.owner and client and client.owner_id != self.owner.id:
            self.add_error("client", "Invalid client.")

        if (
            self.owner
            and social_account
            and social_account.owner_id != self.owner.id
        ):
            self.add_error("social_account", "Invalid social account.")

        return cleaned


class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = [
            "language",
            "company_name",
            "phone",
        ]
