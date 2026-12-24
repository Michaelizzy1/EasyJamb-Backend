from django.core.cache import cache
from rest_framework.test import APITestCase

from apps.exams.models import Test, TestQuestion


class ApiTests(APITestCase):
    def setUp(self):
        cache.clear()
        self.test = Test.objects.create(title="T", is_published=True)
        self.q = TestQuestion.objects.create(
            test=self.test, question="?", option_a="1", option_b="2",
            option_c="3", option_d="4", answer="B",
        )

    def test_answers_are_not_sent(self):
        data = self.client.get("/api/tests/", secure=True).json()
        self.assertNotIn("answerIndex", data[0]["questions"][0])

    def test_result_is_marked_once(self):
        body = {
            "testId": str(self.test.pk), "name": "A", "phone": "1", "school": "S",
            "answers": {str(self.q.pk): 1}, "submittedAt": "2026-12-24T10:00:00",
        }
        first = self.client.post("/api/results/", body, format="json", secure=True)
        second = self.client.post("/api/results/", body, format="json", secure=True)
        self.assertEqual((first.status_code, second.status_code), (201, 200))
        self.assertEqual(self.test.submissions.get().score, 1)
