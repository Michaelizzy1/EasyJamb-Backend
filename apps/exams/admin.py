from django.contrib import admin

from apps.questions.importer import import_tests
from apps.questions.upload import JsonUploadMixin

from .models import Test, TestQuestion


class TestQuestionInline(admin.StackedInline):
    model = TestQuestion
    extra = 1


@admin.register(Test)
class TestAdmin(JsonUploadMixin, admin.ModelAdmin):
    upload_help = "Choose test files in the same shape as sample_tests.json."
    publish_option = True

    def import_data(self, data, request):
        return import_tests(data, publish="publish" in request.POST)

    list_display = ["title", "minutes", "question_count", "is_published", "created_at"]
    list_filter = ["is_published"]
    search_fields = ["title"]
    inlines = [TestQuestionInline]

    @admin.display(description="Questions")
    def question_count(self, obj):
        return obj.questions.count()
