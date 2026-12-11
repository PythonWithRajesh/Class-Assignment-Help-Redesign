"""Django admin configuration for public content models."""
from django.contrib import admin

from .models import QuoteInquiry


@admin.register(QuoteInquiry)
class QuoteInquiryAdmin(admin.ModelAdmin):
    """Admin list and detail configuration for quote inquiries."""

    list_display = (
        "reference_code",
        "email",
        "subject",
        "academic_level",
        "service_type",
        "deadline",
        "status",
        "created_at",
    )
    list_filter = ("status", "academic_level", "service_type", "created_at")
    search_fields = ("reference_code", "email", "subject", "notes")
    readonly_fields = ("reference_code", "created_at")
