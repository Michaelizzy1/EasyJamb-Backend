from rest_framework.generics import ListAPIView
from rest_framework.permissions import AllowAny

from .models import Test
from .serializers import TestSerializer


class PublishedTestList(ListAPIView):
    serializer_class = TestSerializer
    authentication_classes = []
    permission_classes = [AllowAny]

    def get_queryset(self):
        # Published tests that have at least one question.
        return (
            Test.objects.filter(is_published=True, questions__isnull=False)
            .distinct()
            .prefetch_related("questions")
        )
