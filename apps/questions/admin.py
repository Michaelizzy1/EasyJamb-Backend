from django import forms
from django.contrib import admin
from django.utils.html import format_html

from .images import to_data_uri
from .importer import SUBJECTS, import_subject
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


class QuestionForm(forms.ModelForm):
    picture = forms.FileField(
        required=False, label="Add image", help_text="PNG or JPG, up to 150 KB."
    )
    remove_image = forms.BooleanField(required=False)

    class Meta:
        model = Question
        exclude = ["image"]

    def clean_picture(self):
        upload = self.cleaned_data.get("picture")
        if not upload:
            return ""
        try:
            return to_data_uri(upload.read())
        except ValueError as error:
            raise forms.ValidationError(str(error))

    def save(self, commit=True):
        if self.cleaned_data.get("picture"):
            self.instance.image = self.cleaned_data["picture"]
        elif self.cleaned_data.get("remove_image"):
            self.instance.image = ""
        return super().save(commit)


@admin.register(Question)
class QuestionAdmin(JsonUploadMixin, admin.ModelAdmin):
    form = QuestionForm
    readonly_fields = ["current_image"]

    @admin.display(description="Current image")
    def current_image(self, obj):
        if not obj.image:
            return "None"
        return format_html('<img src="{}" style="max-width:320px">', obj.image)

    upload_help = "Choose subject files such as english.json. index.json is not needed."

    subject_choices = SUBJECTS

    def import_data(self, data, request):
        chosen = request.POST.get("subject", "")
        found = data.get("subject") if isinstance(data, dict) else None
        if chosen not in SUBJECTS:
            raise ValueError("Choose a subject.")
        if found and found != chosen:
            raise ValueError(f'is a "{found}" file, but you chose "{chosen}".')
        if isinstance(data, dict):
            data["subject"] = chosen
        return import_subject(data)

    list_display = ["__str__", "subject", "topic", "year", "is_active"]
    list_filter = ["subject", "is_active", "year"]
    search_fields = ["question", "topic", "code"]

    def has_delete_permission(self, request, obj=None):
        # Deleted questions would never be removed from phones. Untick is_active.
        return False
