from rest_framework import status
from rest_framework.parsers import JSONParser
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.throttling import ScopedRateThrottle
from rest_framework.views import APIView

from apps.exams.models import Test

from .models import Submission
from .serializers import SubmissionSerializer


class SubmitResult(APIView):
    authentication_classes = []
    permission_classes = [AllowAny]
    parser_classes = [JSONParser]
    throttle_classes = [ScopedRateThrottle]
    throttle_scope = "results"

    def post(self, request):
        serializer = SubmissionSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data

        ref = data["testId"]
        # Cut long entries to fit, so a result is never stuck on the phone.
        name, phone, school = data["name"][:150], data["phone"][:30], data["school"][:200]
        test = (
            Test.objects.filter(pk=ref).first()
            if ref.isdecimal()
            else None
        )
        if test is None:
            return Response({"detail": "Unknown test."}, status=status.HTTP_400_BAD_REQUEST)

        # Mark on the server.
        questions = list(test.questions.all())
        score = sum(
            data["answers"].get(str(q.pk)) == "ABCDE".index(q.answer) for q in questions
        )

        _, created = Submission.objects.get_or_create(
            test_ref=ref,
            phone=phone,
            submitted_at=data["submittedAt"],
            defaults={
                "test": test,
                "test_title": test.title,
                "name": name,
                "school": school,
                "answers": data["answers"],
                "score": score,
                "total": len(questions),
            },
        )
        # A repeat is also a success, so the app stops retrying.
        code = status.HTTP_201_CREATED if created else status.HTTP_200_OK
        return Response({"received": True}, status=code)
