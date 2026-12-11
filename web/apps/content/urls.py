"""URL routing for the public website content app."""
from django.urls import path

from . import views

app_name = "content"

urlpatterns = [
    path("", views.home, name="home"),
    path("brief-request/", views.submit_brief, name="submit_brief"),
]
