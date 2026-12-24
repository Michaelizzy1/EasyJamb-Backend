from django.contrib import admin

from .importer import import_subject
from .models import Passage, Question, Subject
from .upload import JsonUploadMixin


@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ["name", "slug"]


@admin.register(Passage)
class PassageAdmin(admin.ModelAdmin):
    list_display = ["code", "subject"]
    list_filter = ["subject"]
    search_fields = ["code", "text"]


@admin.register(Question)
class QuestionAdmin(JsonUploadMixin, admin.ModelAdmin):
    upload_help = "Choose subject files such as english.json. index.json is not needed."

    def import_data(self, data, request):
        return import_subject(data)

    list_display = ["__str__", "subject", "topic", "year", "is_active"]
    list_filter = ["subject", "is_active", "year"]
    search_fields = ["question", "topic", "code"]

    def has_delete_permission(self, request, obj=None):
        # Deleted questions would never be removed from phones. Untick is_active.
        return False
