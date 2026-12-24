from django.contrib import admin

from .models import Activation


@admin.register(Activation)
class ActivationAdmin(admin.ModelAdmin):
    list_display = ["device_id", "code", "note", "is_revoked", "created_at"]
    list_filter = ["is_revoked"]
    search_fields = ["device_id", "note"]
    fields = ["device_id", "note", "is_revoked", "code"]
    readonly_fields = ["code"]

    def has_delete_permission(self, request, obj=None):
        # A deleted record cannot switch premium off. Tick "revoked" instead.
        return False

    def save_model(self, request, obj, form, change):
        super().save_model(request, obj, form, change)
        self.message_user(request, f"Activation code for {obj.device_id}: {obj.code}")
