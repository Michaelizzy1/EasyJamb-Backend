import json

from django.contrib import messages
from django.core.exceptions import PermissionDenied
from django.db import transaction
from django.shortcuts import redirect
from django.template.response import TemplateResponse
from django.urls import path


class JsonUploadMixin:
    """Adds an Upload JSON button to a model's admin list."""

    change_list_template = "admin/json_change_list.html"
    upload_help = ""
    publish_option = False

    def import_data(self, data, request):
        raise NotImplementedError

    def get_urls(self):
        view = self.admin_site.admin_view(self.upload_json)
        return [path("upload-json/", view)] + super().get_urls()

    def upload_json(self, request):
        if not self.has_add_permission(request):
            raise PermissionDenied

        if request.method == "POST":
            files = request.FILES.getlist("files")
            added = skipped = 0
            name = ""
            try:
                if not files:
                    raise ValueError("Choose at least one file.")
                # All or nothing: one bad entry cancels the whole upload.
                with transaction.atomic():
                    for file in files:
                        name = file.name
                        data = json.loads(file.read().decode("utf-8-sig"))
                        new, old = self.import_data(data, request)
                        added += new
                        skipped += old
            except Exception as error:
                self.message_user(
                    request, f"Nothing was imported. {name} {error}", messages.ERROR
                )
            else:
                self.message_user(
                    request, f"Added {added}. Skipped {skipped} that already exist."
                )
                return redirect("..")

        context = {
            **self.admin_site.each_context(request),
            "opts": self.model._meta,
            "title": "Upload JSON",
            "help_text": self.upload_help,
            "publish_option": self.publish_option,
        }
        return TemplateResponse(request, "admin/upload_json.html", context)
