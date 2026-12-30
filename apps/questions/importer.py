"""Turns JSON data into database rows. Used by admin uploads and the command."""
from django.core.exceptions import ValidationError

from apps.exams.models import Test, TestQuestion

from .images import check_data_uri
from .models import Passage, Question, Subject


# The subjects the app knows. A new one must be added to the app too.
SUBJECTS = {
    "english": "Use of English",
    "mathematics": "Mathematics",
    "physics": "Physics",
    "chemistry": "Chemistry",
    "biology": "Biology",
    "economics": "Economics",
    "government": "Government",
    "literature": "Literature in English",
    "commerce": "Commerce",
    "accounting": "Principles of Accounts",
    "geography": "Geography",
    "crs": "Christian Religious Studies",
    "irs": "Islamic Studies",
    "agriculture": "Agricultural Science",
    "history": "History",
    "computer": "Computer Studies",
    "home_economics": "Home Economics",
    "hausa": "Hausa",
    "igbo": "Igbo",
    "yoruba": "Yoruba",
    "french": "French",
    "arabic": "Arabic",
    "art": "Art",
    "music": "Music",
    "phe": "Physical and Health Education",
}


def _answer_fields(q):
    options = q.get("options")
    if isinstance(options, list) and len(options) == 5 and not str(options[4] or "").strip():
        options = options[:4]  # an empty option E
    if not isinstance(options, list) or len(options) not in (4, 5):
        raise ValueError("needs four or five options")
    index = q.get("answerIndex")
    if type(index) is not int or not 0 <= index < len(options):
        raise ValueError("answerIndex does not match the options")
    a, b, c, d, e = [str(o) for o in options] + [""] * (5 - len(options))
    return {
        "question": q.get("question") or "",
        "option_a": a, "option_b": b, "option_c": c, "option_d": d,
        "option_e": e,
        "answer": "ABCDE"[index],
    }


def import_subject(data):
    """One subject file, in the same shape as the app's english.json."""
    if not isinstance(data, dict) or "subject" not in data or "questions" not in data:
        raise ValueError('needs "subject" and "questions"')
    slug = data["subject"]
    subject = Subject.objects.filter(slug=slug).first()
    if subject is None:
        subject = Subject(slug=slug, name=SUBJECTS.get(slug, str(slug).title()))
        subject.full_clean()
        subject.save()

    passages = {}
    for code, text in (data.get("passages") or {}).items():
        passage = Passage.objects.filter(code=code).first()
        if passage is None:
            passage = Passage(code=code, subject=subject, text=text)
            passage.full_clean()
            passage.save()
        passages[code] = passage

    added = skipped = 0
    for number, q in enumerate(data["questions"], 1):
        label = q.get("id") or f"question {number}"
        try:
            code = q.get("id")
            if not code:
                raise ValueError('has no "id"')
            if Question.objects.filter(code=code).exists():
                skipped += 1
                continue
            ref = q.get("passage")
            if ref and ref not in passages:
                raise ValueError(f"unknown passage {ref}")
            item = Question(
                code=code,
                subject=subject,
                topic=q.get("topic") or "",
                year=q.get("year") or data.get("year"),
                passage=passages.get(ref),
                explanation=q.get("explanation") or "",
                image=check_data_uri(q["image"]) if q.get("image") else "",
                **_answer_fields(q),
            )
            item.full_clean()
            item.save()
            added += 1
        except (ValueError, ValidationError) as error:
            raise ValueError(f"{label}: {error}") from error
    return added, skipped


def import_tests(data, publish=False):
    """A list of tests, in the same shape as sample_tests.json."""
    tests = data if isinstance(data, list) else [data]
    added = skipped = 0
    for t in tests:
        title = t.get("title") or ""
        try:
            if Test.objects.filter(title=title).exists():
                skipped += 1
                continue
            test = Test(title=title, minutes=t.get("minutes", 30), is_published=publish)
            test.full_clean()
            test.save()
            if not t.get("questions"):
                raise ValueError("has no questions")
            for number, q in enumerate(t["questions"], 1):
                item = TestQuestion(test=test, order=number, **_answer_fields(q))
                item.full_clean()
                item.save()
            added += 1
        except (ValueError, ValidationError) as error:
            raise ValueError(f"Test '{title}': {error}") from error
    return added, skipped
