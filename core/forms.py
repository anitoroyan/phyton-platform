
from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

from .models import (
    Client,
    Campaign,
    Profile,
    SocialAccount,
)


# REGISTRATION

class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True, max_length=254)
    first_name = forms.CharField(max_length=150, required=False)
    last_name = forms.CharField(max_length=150, required=False)

    accept_terms = forms.BooleanField(
        required=True,
        label="Accept Terms of Service",
        error_messages={
            "required": (
                "You must accept the Terms of Service "
                "and acknowledge the Privacy Policy."
            ),
        },
    )

    class Meta:
        model = User
        fields = [
            "username",
            "first_name",
            "last_name",
            "email",
            "password1",
            "password2",
            "accept_terms",
        ]

    def clean_username(self):
        username = self.cleaned_data["username"].strip()

        if username.lower() in {"admin", "administrator", "root", "phyton"}:
            raise forms.ValidationError(
                "This username is reserved."
            )

        if User.objects.filter(username__iexact=username).exists():
            raise forms.ValidationError(
                "This username is already registered."
            )

        return username

    def clean_email(self):
        email = self.cleaned_data["email"].strip().lower()

        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError(
                "This email is already registered."
            )

        return email

    def save(self, commit=True):
        user = super().save(commit=False)

        user.email = self.cleaned_data["email"]
        user.first_name = self.cleaned_data["first_name"].strip()
        user.last_name = self.cleaned_data["last_name"].strip()

        user.is_staff = False
        user.is_superuser = False

        if commit:
            user.save()

        return user


# LOGIN

class LoginForm(forms.Form):
    username = forms.CharField(
        max_length=254,
        widget=forms.TextInput(attrs={
            "autocomplete": "username",
        }),
    )

    password = forms.CharField(
        strip=False,
        widget=forms.PasswordInput(attrs={
            "autocomplete": "current-password",
        }),
    )


# CLIENT MANAGEMENT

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

    def clean_name(self):
        name = self.cleaned_data["name"].strip()

        if not name:
            raise forms.ValidationError(
                "Client name is required."
            )

        return name


# CAMPAIGN MANAGEMENT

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
            "start_date": forms.DateInput(
                format="%Y-%m-%d",
                attrs={"type": "date"}
            ),
            "end_date": forms.DateInput(
                format="%Y-%m-%d",
                attrs={"type": "date"}
            ),
            "description": forms.Textarea(
                attrs={"rows": 4}
            ),
            "budget": forms.NumberInput(
                attrs={"min": "0", "step": "0.01"}
            ),
        }

    def __init__(self, *args, **kwargs):
        self.owner = kwargs.pop("owner", None)

        super().__init__(*args, **kwargs)

        self.fields["client"].queryset = Client.objects.none()
        self.fields["social_account"].queryset = SocialAccount.objects.none()

        if self.owner and self.owner.is_authenticated:
            self.fields["client"].queryset = Client.objects.filter(
                owner=self.owner
            )

            self.fields["social_account"].queryset = SocialAccount.objects.filter(
                owner=self.owner
            )

            self.instance.owner = self.owner

        # Real campaign activation requires API confirmation.
        self.fields["status"].choices = [
            ("draft", "Draft"),
        ]

        if self.instance.pk:
            self.fields["status"].choices = Campaign.STATUS_CHOICES
            self.fields["status"].disabled = True

    def clean_budget(self):
        budget = self.cleaned_data["budget"]

        if not budget.is_finite() or budget < 0:
            raise forms.ValidationError(
                "Please enter a valid budget."
            )

        return budget

    def clean_currency(self):
        currency = self.cleaned_data["currency"].strip().upper()

        if currency not in {"USD", "AMD", "EUR"}:
            raise forms.ValidationError(
                "Unsupported currency."
            )

        return currency

    def clean(self):
        cleaned = super().clean()

        start = cleaned.get("start_date")
        end = cleaned.get("end_date")
        client = cleaned.get("client")
        social_account = cleaned.get("social_account")

        if not self.owner or not self.owner.is_authenticated:
            raise forms.ValidationError(
                "Authentication is required."
            )

        if start and end and end < start:
            self.add_error(
                "end_date",
                "End date cannot be before start date."
            )

        if client and client.owner_id != self.owner.id:
            self.add_error(
                "client",
                "Invalid client."
            )

        if social_account:
            if social_account.owner_id != self.owner.id:
                self.add_error(
                    "social_account",
                    "Invalid social account."
                )

            elif (
                client
                and social_account.client_id
                and social_account.client_id != client.id
            ):
                self.add_error(
                    "social_account",
                    "This account belongs to another client."
                )

        return cleaned


# PROFILE SETTINGS

class ProfileForm(forms.ModelForm):

    class Meta:
        model = Profile
        fields = [
            "language",
            "company_name",
            "phone",
        ]

        widgets = {
            "phone": forms.TextInput(attrs={
                "type": "tel",
                "autocomplete": "tel",
            }),
            "company_name": forms.TextInput(attrs={
                "autocomplete": "organization",
            }),
        }
