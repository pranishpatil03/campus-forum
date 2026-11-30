from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from .models import Workshop, Profile, WorkshopProposal, validate_profile_image

class SignUpForm(UserCreationForm):
    first_name = forms.CharField(max_length=60, required=True)
    email = forms.EmailField(required=True)
    photo = forms.ImageField(required=False, validators=[validate_profile_image])
    class Meta:
        model = User
        fields = ("username", "first_name", "email", "password1", "password2", "photo")
    def clean_email(self):
        email = self.cleaned_data["email"].lower()
        if User.objects.filter(email__iexact=email).exists():
            raise ValidationError("An account with this email already exists.")
        return email

class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ["photo"]

class WorkshopForm(forms.ModelForm):
    class Meta:
        model = Workshop
        fields = ["title", "speaker_name", "session_date", "start_time", "end_time", "venue", "seat_limit", "description"]
        widgets = {
            "session_date": forms.DateInput(attrs={"type": "date"}),
            "start_time": forms.TimeInput(attrs={"type": "time"}),
            "end_time": forms.TimeInput(attrs={"type": "time"}),
            "description": forms.Textarea(attrs={"rows": 5}),
        }

class ProposalForm(forms.ModelForm):
    class Meta:
        model = WorkshopProposal
        fields = ["proposed_title", "proposed_speaker", "preferred_date", "proposed_venue", "expected_seats", "details"]
        widgets = {"preferred_date": forms.DateInput(attrs={"type": "date"}), "details": forms.Textarea(attrs={"rows": 5})}
