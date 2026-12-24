import json
from pathlib import Path

from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from apps.questions.importer import import_subject


class Command(BaseCommand):
    help = "Imports the app's question JSON files. Existing questions are left alone."

    def add_arguments(self, parser):
        parser.add_argument("folder", help="The folder that holds index.json")

    @transaction.atomic
    def handle(self, *args, **options):
        folder = Path(options["folder"])
        if not (folder / "index.json").exists():
            raise CommandError(f"No index.json in {folder}")

        def read(name):
            return json.loads((folder / f"{name}.json").read_text(encoding="utf-8"))

        added = skipped = 0
        for slug in read("index")["subjects"]:
            try:
                new, old = import_subject(read(slug))
            except ValueError as error:
                raise CommandError(f"{slug}.json {error}") from error
            added += new
            skipped += old
        self.stdout.write(self.style.SUCCESS(f"Added {added}, skipped {skipped}."))
