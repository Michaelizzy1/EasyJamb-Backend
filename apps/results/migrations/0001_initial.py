import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True

    dependencies = [("exams", "0001_initial")]

    operations = [
        migrations.CreateModel(
            name="Submission",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("test_ref", models.CharField(max_length=50)),
                ("test_title", models.CharField(max_length=150)),
                ("name", models.CharField(max_length=150)),
                ("phone", models.CharField(max_length=30)),
                ("school", models.CharField(max_length=200)),
                ("answers", models.JSONField(default=dict)),
                ("score", models.PositiveSmallIntegerField()),
                ("total", models.PositiveSmallIntegerField()),
                ("submitted_at", models.DateTimeField()),
                ("received_at", models.DateTimeField(auto_now_add=True)),
                ("test", models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name="submissions", to="exams.test")),
            ],
            options={"ordering": ["-received_at"]},
        ),
        migrations.AddConstraint(
            model_name="submission",
            constraint=models.UniqueConstraint(fields=("test_ref", "phone", "submitted_at"), name="unique_submission"),
        ),
    ]
