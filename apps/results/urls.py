from django.urls import path

from .views import SubmitResult

urlpatterns = [
    path("results/", SubmitResult.as_view(), name="submit-result"),
]
