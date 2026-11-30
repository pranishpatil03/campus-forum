from django.conf import settings
from django.core.exceptions import ValidationError
from django.core.validators import MinValueValidator
from django.db import models
from django.utils import timezone
from PIL import Image
from pathlib import Path

def validate_profile_image(image):
    max_size = 2 * 1024 * 1024
    if image.size > max_size:
        raise ValidationError("Profile image must be 2 MB or smaller.")
    allowed_extensions = {".jpg", ".jpeg", ".png", ".webp"}
    if Path(image.name).suffix.lower() not in allowed_extensions:
        raise ValidationError("Only JPG, PNG and WEBP file extensions are allowed.")
    try:
        img = Image.open(image)
        img.verify()
        if img.format not in ("JPEG", "PNG", "WEBP"):
            raise ValidationError("Only JPG, PNG and WEBP images are allowed.")
    except (OSError, ValueError):
        raise ValidationError("Upload a valid JPG, PNG or WEBP image.")
    finally:
        image.seek(0)

class Profile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="profile")
    photo = models.ImageField(upload_to="profiles/", blank=True, null=True, validators=[validate_profile_image])
    updated_at = models.DateTimeField(auto_now=True)
    def __str__(self):
        return f"{self.user.username}'s profile"

class Workshop(models.Model):
    title = models.CharField(max_length=180)
    speaker_name = models.CharField(max_length=120)
    session_date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()
    venue = models.CharField(max_length=160)
    seat_limit = models.PositiveIntegerField(validators=[MinValueValidator(1)])
    description = models.TextField()
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="workshops")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    class Meta:
        ordering = ["session_date", "start_time"]
    def clean(self):
        errors = {}
        if self.seat_limit is not None and self.seat_limit < 1:
            errors["seat_limit"] = "Seat capacity must be at least 1."
        if self.start_time and self.end_time and self.end_time <= self.start_time:
            errors["end_time"] = "End time must be later than start time."
        if self.session_date and self.session_date < timezone.localdate():
            errors["session_date"] = "Workshop date cannot be in the past."
        if errors:
            raise ValidationError(errors)
    @property
    def is_upcoming(self):
        return self.session_date >= timezone.localdate()
    def __str__(self):
        return self.title

class WorkshopProposal(models.Model):
    STATUS_CHOICES = [("pending", "Pending review"), ("approved", "Approved"), ("declined", "Declined")]
    proposed_title = models.CharField(max_length=180)
    proposed_speaker = models.CharField(max_length=120)
    preferred_date = models.DateField()
    proposed_venue = models.CharField(max_length=160)
    expected_seats = models.PositiveIntegerField(validators=[MinValueValidator(1)])
    details = models.TextField()
    submitted_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    status = models.CharField(max_length=12, choices=STATUS_CHOICES, default="pending")
    submitted_at = models.DateTimeField(auto_now_add=True)
    def clean(self):
        if self.preferred_date and self.preferred_date < timezone.localdate():
            raise ValidationError({"preferred_date": "Proposal date must be today or in the future."})
    def __str__(self):
        return self.proposed_title
