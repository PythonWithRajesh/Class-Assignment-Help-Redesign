"""App configuration for the content app."""
from django.apps import AppConfig


class ContentConfig(AppConfig):
    """Configuration class for the public website content app."""

    default_auto_field = "django.db.models.BigAutoField"
    name = "apps.content"
    verbose_name = "Public Content"
