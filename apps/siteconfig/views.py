from rest_framework.exceptions import NotFound
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import AppSettings


class CurrentSettings(APIView):
    authentication_classes = []
    permission_classes = [AllowAny]

    def get(self, request):
        s = AppSettings.objects.first()
        if s is None:
            raise NotFound("Settings have not been added yet.")
        return Response({
            "price": s.price,
            "bankName": s.bank_name,
            "accountName": s.account_name,
            "accountNumber": s.account_number,
            "whatsapp": s.whatsapp,
            "phone": s.phone,
            "email": s.email,
            "freeYears": [int(y) for y in s.free_years.split(",") if y.strip()],
        })
