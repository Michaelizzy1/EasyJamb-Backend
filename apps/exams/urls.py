from django.urls import path

from .views import PublishedTestList

urlpatterns = [
    path("tests/", PublishedTestList.as_view(), name="test-list"),
]
