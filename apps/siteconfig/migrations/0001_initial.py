import django.core.validators
from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="AppSettings",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("price", models.PositiveIntegerField(help_text="In naira.")),
                ("bank_name", models.CharField(max_length=100)),
                ("account_name", models.CharField(max_length=150)),
                ("account_number", models.CharField(max_length=20)),
                ("whatsapp", models.CharField(help_text="Like 2348012345678, no + sign.", max_length=20)),
                ("phone", models.CharField(max_length=20)),
                ("email", models.EmailField(max_length=254)),
                ("free_years", models.CharField(blank=True, help_text="Like 2015, 2016", max_length=100, validators=[django.core.validators.RegexValidator("^\\s*\\d{4}(\\s*,\\s*\\d{4})*\\s*$", "Use years like 2015, 2016")])),
                ("updated_at", models.DateTimeField(auto_now=True)),
            ],
            options={"verbose_name": "app settings", "verbose_name_plural": "app settings"},
        ),
    ]
