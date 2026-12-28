import uuid

from django.core.exceptions import ValidationError
from django.db import models
from django.utils import timezone


def new_code():
    return f"q_{uuid.uuid4().hex[:12]}"


class Subject(models.Model):
    slug = models.SlugField(
        unique=True, help_text="Must match the app, e.g. english, mathematics."
    )
    name = models.CharField(max_length=80)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        # Phones must download these questions again.
        self.questions.update(updated_at=timezone.now())


class Passage(models.Model):
    code = models.CharField(max_length=50, unique=True)
    subject = models.ForeignKey(Subject, on_delete=models.PROTECT)
    text = models.TextField()

    def __str__(self):
        return self.code

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        # Phones must download these questions again.
        self.questions.update(updated_at=timezone.now())


class Question(models.Model):
    ANSWERS = [("A", "A"), ("B", "B"), ("C", "C"), ("D", "D"), ("E", "E")]

    # The id the app knows the question by.
    code = models.CharField(max_length=50, unique=True, default=new_code, editable=False)
    subject = models.ForeignKey(Subject, on_delete=models.PROTECT, related_name="questions")
    topic = models.CharField(max_length=100, blank=True)
    year = models.PositiveSmallIntegerField(null=True, blank=True)
    passage = models.ForeignKey(
        Passage, null=True, blank=True, on_delete=models.PROTECT, related_name="questions"
    )
    question = models.TextField()
    option_a = models.CharField(max_length=500)
    option_b = models.CharField(max_length=500)
    option_c = models.CharField(max_length=500)
    option_d = models.CharField(max_length=500)
    option_e = models.CharField(max_length=500, blank=True)
    answer = models.CharField(max_length=1, choices=ANSWERS)
    explanation = models.TextField(blank=True)
    image = models.TextField(blank=True)  # a data URI, see images.py
    is_active = models.BooleanField(default=True, help_text="Untick to remove from the app.")
    updated_at = models.DateTimeField(auto_now=True, db_index=True)

    class Meta:
        ordering = ["subject", "id"]

    def __str__(self):
        return self.question[:60]

    def clean(self):
        if self.answer == "E" and not self.option_e.strip():
            raise ValidationError({"answer": "There is no option E."})
        if self.passage_id and self.subject_id and self.passage.subject_id != self.subject_id:
            raise ValidationError({"passage": "This passage belongs to another subject."})
