"""Root URL configuration for Class Assignment Help."""
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("apps.content.urls")),
]
