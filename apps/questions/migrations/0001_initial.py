import django.db.models.deletion
from django.db import migrations, models

import apps.questions.models


def pk():
    return models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")


class Migration(migrations.Migration):
    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="Subject",
            fields=[
                ("id", pk()),
                ("slug", models.SlugField(help_text="Must match the app, e.g. english, mathematics.", unique=True)),
                ("name", models.CharField(max_length=80)),
            ],
            options={"ordering": ["name"]},
        ),
        migrations.CreateModel(
            name="Passage",
            fields=[
                ("id", pk()),
                ("code", models.CharField(max_length=50, unique=True)),
                ("text", models.TextField()),
                ("subject", models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, to="questions.subject")),
            ],
        ),
        migrations.CreateModel(
            name="Question",
            fields=[
                ("id", pk()),
                ("code", models.CharField(default=apps.questions.models.new_code, editable=False, max_length=50, unique=True)),
                ("topic", models.CharField(blank=True, max_length=100)),
                ("year", models.PositiveSmallIntegerField(blank=True, null=True)),
                ("question", models.TextField()),
                ("option_a", models.CharField(max_length=500)),
                ("option_b", models.CharField(max_length=500)),
                ("option_c", models.CharField(max_length=500)),
                ("option_d", models.CharField(max_length=500)),
                ("answer", models.CharField(choices=[("A", "A"), ("B", "B"), ("C", "C"), ("D", "D")], max_length=1)),
                ("explanation", models.TextField(blank=True)),
                ("is_active", models.BooleanField(default=True, help_text="Untick to remove from the app.")),
                ("updated_at", models.DateTimeField(auto_now=True, db_index=True)),
                ("passage", models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.PROTECT, related_name="questions", to="questions.passage")),
                ("subject", models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name="questions", to="questions.subject")),
            ],
            options={"ordering": ["subject", "id"]},
        ),
    ]
