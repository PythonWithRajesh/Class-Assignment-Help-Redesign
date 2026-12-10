"""Views for the public website content app."""
from django.shortcuts import render

from .data import get_homepage_context


def home(request):
    """Render the Part 1 redesigned academic homepage."""
    context = get_homepage_context()
    return render(request, "content/home.html", context)
