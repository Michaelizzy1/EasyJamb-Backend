from django.core.exceptions import ValidationError
from django.core.validators import MinValueValidator
from django.db import models


class Test(models.Model):
    title = models.CharField(max_length=150)
    minutes = models.PositiveSmallIntegerField(
        default=30, validators=[MinValueValidator(1)]
    )
    is_published = models.BooleanField(
        default=False, help_text="Students only see published tests."
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.title


class TestQuestion(models.Model):
    ANSWERS = [("A", "A"), ("B", "B"), ("C", "C"), ("D", "D"), ("E", "E")]

    test = models.ForeignKey(Test, on_delete=models.CASCADE, related_name="questions")
    order = models.PositiveSmallIntegerField(default=0)
    question = models.TextField()
    option_a = models.CharField(max_length=500)
    option_b = models.CharField(max_length=500)
    option_c = models.CharField(max_length=500)
    option_d = models.CharField(max_length=500)
    option_e = models.CharField(max_length=500, blank=True)
    answer = models.CharField(max_length=1, choices=ANSWERS)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return self.question[:60]

    def clean(self):
        if self.answer == "E" and not self.option_e.strip():
            raise ValidationError({"answer": "There is no option E."})
