from django.core.validators import RegexValidator
from django.db import models

YEARS = RegexValidator(r"^\s*\d{4}(\s*,\s*\d{4})*\s*$", "Use years like 2015, 2016")


class AppSettings(models.Model):
    price = models.PositiveIntegerField(help_text="In naira.")
    bank_name = models.CharField(max_length=100)
    account_name = models.CharField(max_length=150)
    account_number = models.CharField(max_length=20)
    whatsapp = models.CharField(max_length=20, help_text="Like 2348012345678, no + sign.")
    phone = models.CharField(max_length=20)
    email = models.EmailField()
    free_years = models.CharField(
        max_length=100, blank=True, validators=[YEARS], help_text="Like 2015, 2016"
    )
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "app settings"
        verbose_name_plural = "app settings"

    def __str__(self):
        return "App settings"

    def save(self, *args, **kwargs):
        self.pk = 1  # There is only ever one record.
        super().save(*args, **kwargs)
