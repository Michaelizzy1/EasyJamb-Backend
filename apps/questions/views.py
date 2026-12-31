from django.utils import timezone
from django.utils.crypto import constant_time_compare
from django.utils.dateparse import parse_datetime
from rest_framework.exceptions import ValidationError
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.activations.models import Activation
from apps.siteconfig.models import AppSettings

from .models import Question, Subject
from .serializers import QuestionSerializer


def is_premium(request):
    """The phone must be registered in admin, not revoked, and send its code."""
    device_id = request.headers.get("X-Device-Id", "").strip().upper()
    code = request.headers.get("X-Activation-Code", "").strip().upper()
    if not device_id or not code:
        return False
    activation = Activation.objects.filter(device_id=device_id, is_revoked=False).first()
    if activation is None or not activation.code:
        return False
    return constant_time_compare(code.encode(), activation.code.encode())


class QuestionChanges(APIView):
    authentication_classes = []
    permission_classes = [AllowAny]

    def get(self, request):
        # Taken before the query, so nothing saved meanwhile is missed.
        server_time = timezone.now().isoformat().replace("+00:00", "Z")
        questions = Question.objects.select_related("subject", "passage")

        since = request.query_params.get("since")
        if since:
            try:
                moment = parse_datetime(since)
            except ValueError:
                moment = None
            if moment is None or timezone.is_naive(moment):
                raise ValidationError({"since": "Send back the last server_time."})
        else:
            moment = None

        app = AppSettings.objects.first()
        # New settings may free more years, so free phones start again.
        if app and moment and app.updated_at >= moment:
            moment = None
        if moment:
            questions = questions.filter(updated_at__gte=moment)

        removed = questions.filter(is_active=False).values_list("code", flat=True)
        available = questions.filter(is_active=True)
        if not is_premium(request):
            # Same default as the app when there are no settings yet.
            free = [2015, 2016] if app is None else [
                int(y) for y in app.free_years.split(",") if y.strip()
            ]
            # Questions with no year are for premium phones only.
            available = available.filter(year__in=free)
        # Every year on offer, without the questions, so free phones can show
        # the locked ones. Not limited by "since".
        years = {}
        for slug, year in (
            Question.objects.filter(is_active=True, year__isnull=False)
            .values_list("subject__slug", "year")
            .distinct()
            .order_by()
        ):
            years.setdefault(slug, []).append(year)

        return Response({
            "years": years,
            "server_time": server_time,
            "subjects": list(Subject.objects.values("slug", "name")),
            "questions": QuestionSerializer(available, many=True).data,
            "removed": list(removed),
        })
