"""Views for the public website content app."""
import json

from django.contrib import messages
from django.http import JsonResponse
from django.shortcuts import redirect, render
from django.urls import reverse
from django.views.decorators.http import require_POST

from .data import get_homepage_context
from .forms import QuoteInquiryForm


def _is_json_request(request) -> bool:
    """Return True when the caller expects a JSON response."""
    accept_header = request.headers.get("Accept", "")
    return (
        request.headers.get("X-Requested-With") == "XMLHttpRequest"
        or "application/json" in accept_header
        or request.content_type == "application/json"
    )


def home(request):
    """Render the redesigned academic homepage."""
    context = get_homepage_context()
    context["brief_form"] = QuoteInquiryForm()
    return render(request, "content/home.html", context)


@require_POST
def submit_brief(request):
    """Validate and persist a homepage quote/brief request."""
    if request.content_type == "application/json":
        try:
            payload = json.loads(request.body.decode("utf-8") or "{}")
        except json.JSONDecodeError:
            return JsonResponse({"ok": False, "error": "Invalid JSON payload."}, status=400)
        form = QuoteInquiryForm(payload)
    else:
        form = QuoteInquiryForm(request.POST)

    if form.is_valid():
        inquiry = form.save()
        success_msg = (
            f"Brief received ({inquiry.reference_code}) for {inquiry.subject}. "
            "Our academic support desk will follow up within 30 minutes."
        )
        if _is_json_request(request):
            return JsonResponse(
                {
                    "ok": True,
                    "reference_code": inquiry.reference_code,
                    "message": success_msg,
                },
                status=201,
            )
        messages.success(request, success_msg)
        return redirect(f"{reverse('content:home')}#contact")

    if _is_json_request(request):
        return JsonResponse(
            {
                "ok": False,
                "message": "Please check the highlighted brief fields and try again.",
                "errors": form.errors,
            },
            status=400,
        )

    context = get_homepage_context()
    context["brief_form"] = form
    return render(request, "content/home.html", context, status=400)
