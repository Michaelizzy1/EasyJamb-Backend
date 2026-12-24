from django.db import models


class Submission(models.Model):
    # Kept even if the test is later deleted.
    test = models.ForeignKey(
        "exams.Test",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="submissions",
    )
    test_ref = models.CharField(max_length=50)
    test_title = models.CharField(max_length=150)
    name = models.CharField(max_length=150)
    phone = models.CharField(max_length=30)
    school = models.CharField(max_length=200)
    answers = models.JSONField(default=dict)
    score = models.PositiveSmallIntegerField()
    total = models.PositiveSmallIntegerField()
    submitted_at = models.DateTimeField()
    received_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-received_at"]
        constraints = [
            # A retried send has the same three values.
            models.UniqueConstraint(
                fields=["test_ref", "phone", "submitted_at"],
                name="unique_submission",
            )
        ]

    def __str__(self):
        return f"{self.name} - {self.test_title}"
