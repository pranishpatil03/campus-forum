from django.contrib import admin
from .models import Workshop, Profile, WorkshopProposal

@admin.register(Workshop)
class WorkshopAdmin(admin.ModelAdmin):
    list_display = ("title", "speaker_name", "session_date", "venue", "seat_limit", "created_by")
    list_filter = ("session_date",)
    search_fields = ("title", "speaker_name", "venue")

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "updated_at")

@admin.register(WorkshopProposal)
class ProposalAdmin(admin.ModelAdmin):
    list_display = ("proposed_title", "proposed_speaker", "preferred_date", "status", "submitted_by")
    list_filter = ("status",)
    search_fields = ("proposed_title", "proposed_speaker")
