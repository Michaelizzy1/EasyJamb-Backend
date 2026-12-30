"""Reads question files from a zip laid out like the app: subject/file.json."""
import json
import zipfile
from pathlib import PurePosixPath


def read_zip(file, subjects):
    """Returns [(path, data)] for every question file, and the paths left out."""
    found, ignored = [], []
    with zipfile.ZipFile(file) as archive:
        for name in sorted(archive.namelist()):
            path = PurePosixPath(name)
            if (path.suffix != ".json" or path.name == "index.json"
                    or path.name.startswith(".") or "__MACOSX" in path.parts):
                continue
            try:
                data = json.loads(archive.read(name).decode("utf-8-sig"))
            except ValueError as error:
                raise ValueError(f"{name}: {error}") from error
            if not isinstance(data, dict) or "questions" not in data:
                ignored.append(name)
                continue
            folder = path.parent.name
            if folder in subjects and data.setdefault("subject", folder) != folder:
                raise ValueError(
                    f'{name}: says "{data["subject"]}" but is in the {folder} folder.'
                )
            found.append((name, data))
    if not found:
        raise ValueError("No question files were found in the zip.")
    return found, ignored
