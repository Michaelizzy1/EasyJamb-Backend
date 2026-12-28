"""Question images are kept in the database as text, so no file hosting is needed."""
import base64

MAX_BYTES = 150_000
TYPES = {b"\x89PNG\r\n\x1a\n": "png", b"\xff\xd8\xff": "jpeg"}


def to_data_uri(raw):
    if len(raw) > MAX_BYTES:
        raise ValueError("The image is over 150 KB. Make it smaller first.")
    for start, kind in TYPES.items():
        if raw.startswith(start):
            return f"data:image/{kind};base64,{base64.b64encode(raw).decode()}"
    raise ValueError("Use a PNG or JPG image.")


def check_data_uri(value):
    """For an "image" line in a JSON upload."""
    header, _, body = str(value).partition(",")
    if header not in ("data:image/png;base64", "data:image/jpeg;base64"):
        raise ValueError("image must be a PNG or JPG data URI")
    return to_data_uri(base64.b64decode(body, validate=True))
