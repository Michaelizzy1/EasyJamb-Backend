from django.test import override_settings
from rest_framework.test import APITestCase

from apps.activations.models import Activation

from .models import Question, Subject


@override_settings(ACTIVATION_SECRET="t" * 40)
class PremiumQuestionTests(APITestCase):
    def setUp(self):
        subject = Subject.objects.create(slug="english", name="English")
        for code, year in (("free", 2015), ("paid", 2020), ("practice", None)):
            Question.objects.create(
                code=code, subject=subject, year=year, question="?", option_a="1",
                option_b="2", option_c="3", option_d="4", answer="A",
            )

    def ids(self, **headers):
        data = self.client.get("/api/questions/", secure=True, headers=headers).json()
        return {q["id"] for q in data["questions"]}

    def test_only_activated_phones_get_all_years(self):
        phone = Activation.objects.create(device_id="ABCD2345")
        headers = {"X-Device-Id": phone.device_id, "X-Activation-Code": phone.code}
        self.assertEqual(self.ids(), {"free"})
        self.assertEqual(self.ids(**headers), {"free", "paid", "practice"})
        phone.is_revoked = True
        phone.save()
        self.assertEqual(self.ids(**headers), {"free"})
