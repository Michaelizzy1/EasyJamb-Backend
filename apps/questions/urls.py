from django.urls import path

from .views import QuestionChanges

urlpatterns = [
    path("questions/", QuestionChanges.as_view(), name="question-changes"),
]
