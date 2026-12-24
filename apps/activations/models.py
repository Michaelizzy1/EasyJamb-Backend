import hashlib
import hmac

from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import models


def activation_code(device_id: str) -> str:
    """Same calculation as activation_code.dart."""
    return hmac.new(
        settings.ACTIVATION_SECRET.encode(),
        device_id.strip().upper().encode(),
        hashlib.sha256,
    ).hexdigest()[:10].upper()


class Activation(models.Model):
    device_id = models.CharField("Phone ID", max_length=100, unique=True)
    note = models.CharField(
        max_length=200, blank=True, help_text="Student name, phone or payment reference."
    )
    is_revoked = models.BooleanField(
        "revoked", default=False, help_text="Tick to turn off premium on this phone."
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.device_id

    def clean(self):
        if not settings.ACTIVATION_SECRET:
            raise ValidationError("Set ACTIVATION_SECRET in .env first.")
        self.device_id = self.device_id.strip().upper()

    def save(self, *args, **kwargs):
        self.device_id = self.device_id.strip().upper()
        super().save(*args, **kwargs)

    @property
    def code(self):
        return activation_code(self.device_id) if settings.ACTIVATION_SECRET else ""
