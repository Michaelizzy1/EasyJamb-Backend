from rest_framework import serializers

from .models import Question


class QuestionSerializer(serializers.ModelSerializer):
    # Same field names as the app's JSON files.
    id = serializers.CharField(source="code")
    subject = serializers.CharField(source="subject.slug")
    passage = serializers.SerializerMethodField()
    options = serializers.SerializerMethodField()
    answerIndex = serializers.SerializerMethodField()

    class Meta:
        model = Question
        fields = ["id", "subject", "topic", "year", "passage", "question",
                  "options", "answerIndex", "explanation", "image"]

    def get_passage(self, obj):
        return obj.passage.text if obj.passage else None

    def get_options(self, obj):
        options = [obj.option_a, obj.option_b, obj.option_c, obj.option_d]
        return options + [obj.option_e] if obj.option_e else options

    def get_answerIndex(self, obj):
        return "ABCDE".index(obj.answer)
