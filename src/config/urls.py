from django.contrib import admin
from django.urls import path

from config.health import health_live, health_ready


urlpatterns = [
    path("admin/", admin.site.urls),
    path("health/live/", health_live, name="health_live"),
    path("health/ready/", health_ready, name="health_ready"),
]
