from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Activation


class ActivationStatus(APIView):
    authentication_classes = []
    permission_classes = [AllowAny]

    def get(self, request):
        device_id = request.query_params.get("device_id", "").strip().upper()
        revoked = Activation.objects.filter(device_id=device_id, is_revoked=True)
        return Response({"revoked": revoked.exists()})
