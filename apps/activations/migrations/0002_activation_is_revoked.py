from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [("activations", "0001_initial")]

    operations = [
        migrations.AddField(
            model_name="activation",
            name="is_revoked",
            field=models.BooleanField(
                default=False,
                help_text="Tick to turn off premium on this phone.",
                verbose_name="revoked",
            ),
        ),
    ]
