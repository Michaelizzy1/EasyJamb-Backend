from django.contrib import admin

from .models import AppSettings


@admin.register(AppSettings)
class AppSettingsAdmin(admin.ModelAdmin):
    list_display = ["__str__", "price", "bank_name", "updated_at"]

    def has_add_permission(self, request):
        return super().has_add_permission(request) and not AppSettings.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False
