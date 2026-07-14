from django.contrib import admin
from django.urls import include, path

from apps.pages.views import robots_txt

urlpatterns = [
    path("admin/", admin.site.urls),
    path("robots.txt", robots_txt),
    path("", include("apps.enrollments.urls")),
    path("", include("apps.pages.urls")),
]
