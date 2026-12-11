"""Database models for public website brief and quote inquiries."""
import uuid

from django.db import models


def generate_reference_code() -> str:
    """Generate a short, readable inquiry reference code."""
    return f"CAH-{uuid.uuid4().hex[:6].upper()}"


class QuoteInquiry(models.Model):
    """Stores assignment brief and quote requests submitted from the homepage."""

    class AcademicLevel(models.TextChoices):
        UNDERGRADUATE = "undergraduate", "Undergraduate"
        MASTERS = "masters", "Master's / Graduate"
        DOCTORAL = "doctoral", "Doctoral / PhD"

    class ServiceType(models.TextChoices):
        WRITING = "writing", "Essays & Research Papers"
        STEM = "stem", "STEM & Coding Assignments"
        CASE = "case", "Case Studies & Business Reports"
        THESIS = "thesis", "Dissertation & Thesis Support"
        EDITING = "editing", "Proofreading & Academic Editing"
        LAB = "lab", "Lab Reports & Data Analysis"

    class Status(models.TextChoices):
        NEW = "new", "New"
        REVIEWING = "reviewing", "Reviewing"
        QUOTED = "quoted", "Quoted"

    reference_code = models.CharField(
        max_length=16,
        unique=True,
        default=generate_reference_code,
        editable=False,
    )
    email = models.EmailField()
    subject = models.CharField(max_length=140)
    academic_level = models.CharField(
        max_length=24,
        choices=AcademicLevel.choices,
        default=AcademicLevel.UNDERGRADUATE,
    )
    service_type = models.CharField(
        max_length=24,
        choices=ServiceType.choices,
        default=ServiceType.WRITING,
    )
    deadline = models.CharField(max_length=80)
    estimated_pages = models.PositiveSmallIntegerField(default=4)
    notes = models.TextField(blank=True)
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.NEW,
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Quote Inquiry"
        verbose_name_plural = "Quote Inquiries"

    def __str__(self) -> str:
        return f"{self.reference_code} • {self.subject} ({self.email})"
