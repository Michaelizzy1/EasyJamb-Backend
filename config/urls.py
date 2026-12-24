from django.contrib import admin
from django.urls import include, path

from apps.siteconfig.views import CurrentSettings

admin.site.site_header = "EasyJamb Admin"

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", include("apps.exams.urls")),
    path("api/", include("apps.results.urls")),
    path("api/", include("apps.questions.urls")),
    path("api/", include("apps.activations.urls")),
    path("api/config/", CurrentSettings.as_view(), name="app-config"),
]
