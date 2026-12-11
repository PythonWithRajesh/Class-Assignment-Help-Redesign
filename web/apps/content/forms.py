"""Forms and validation for homepage brief and quote requests."""
from django import forms

from .models import QuoteInquiry


class QuoteInquiryForm(forms.ModelForm):
    """Validates quick academic brief submissions from the Contact CTA section."""

    class Meta:
        model = QuoteInquiry
        fields = [
            "email",
            "subject",
            "academic_level",
            "service_type",
            "deadline",
            "estimated_pages",
            "notes",
        ]
        widgets = {
            "email": forms.EmailInput(
                attrs={
                    "id": "brief-email",
                    "placeholder": "you@university.edu",
                    "autocomplete": "email",
                }
            ),
            "subject": forms.TextInput(
                attrs={
                    "id": "brief-subject",
                    "placeholder": "e.g., Econometrics, Python, Nursing",
                }
            ),
            "academic_level": forms.Select(attrs={"id": "brief-level"}),
            "service_type": forms.Select(attrs={"id": "brief-service"}),
            "deadline": forms.TextInput(
                attrs={
                    "id": "brief-deadline",
                    "placeholder": "e.g., 3 days / Dec 18",
                }
            ),
            "estimated_pages": forms.NumberInput(
                attrs={
                    "id": "brief-pages",
                    "min": 1,
                    "max": 120,
                }
            ),
            "notes": forms.Textarea(
                attrs={
                    "id": "brief-notes",
                    "rows": 3,
                    "placeholder": "Word count, citation format (APA/MLA/IEEE), or rubric details...",
                }
            ),
        }

    def clean_subject(self) -> str:
        """Trim and require non-empty subject description."""
        subject = (self.cleaned_data.get("subject") or "").strip()
        if len(subject) < 2:
            raise forms.ValidationError("Please enter your subject area (at least 2 characters).")
        return subject

    def clean_deadline(self) -> str:
        """Trim and require a target deadline."""
        deadline = (self.cleaned_data.get("deadline") or "").strip()
        if not deadline:
            raise forms.ValidationError("Please specify your target deadline.")
        return deadline

    def clean_estimated_pages(self) -> int:
        """Ensure page/unit count stays within realistic bounds."""
        pages = self.cleaned_data.get("estimated_pages") or 1
        if pages < 1 or pages > 120:
            raise forms.ValidationError("Please choose between 1 and 120 pages/units.")
        return pages
