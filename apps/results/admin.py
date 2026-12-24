import csv

from django.contrib import admin
from django.http import HttpResponse

from .models import Submission


def safe(value):
    """Stops spreadsheet apps from running typed text as a formula."""
    text = str(value)
    return "'" + text if text.startswith(("=", "+", "-", "@")) else text


@admin.register(Submission)
class SubmissionAdmin(admin.ModelAdmin):
    list_display = ["name", "school", "phone", "test_title", "score", "total", "submitted_at"]
    list_filter = ["test_title", "school"]
    search_fields = ["name", "phone", "school"]
    actions = ["export_csv"]

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False

    @admin.action(description="Download selected as CSV", permissions=["view"])
    def export_csv(self, request, queryset):
        response = HttpResponse(content_type="text/csv; charset=utf-8")
        response["Content-Disposition"] = 'attachment; filename="results.csv"'
        writer = csv.writer(response)
        writer.writerow(["Name", "School", "Phone", "Test", "Score", "Total", "Submitted"])
        for s in queryset:
            writer.writerow(
                [safe(s.name), safe(s.school), safe(s.phone), safe(s.test_title),
                 s.score, s.total, s.submitted_at.isoformat()]
            )
        return response
