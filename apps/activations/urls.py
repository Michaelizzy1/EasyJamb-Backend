from django.urls import path

from .views import ActivationStatus

urlpatterns = [
    path("activation/", ActivationStatus.as_view(), name="activation-status"),
]
