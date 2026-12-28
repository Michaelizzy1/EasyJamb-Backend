from rest_framework import serializers

from .models import Test, TestQuestion


class TestQuestionSerializer(serializers.ModelSerializer):
    # The app reads ids as strings.
    id = serializers.CharField()
    options = serializers.SerializerMethodField()

    class Meta:
        model = TestQuestion
        fields = ["id", "question", "options"]

    def get_options(self, obj):
        options = [obj.option_a, obj.option_b, obj.option_c, obj.option_d]
        return options + [obj.option_e] if obj.option_e else options


class TestSerializer(serializers.ModelSerializer):
    id = serializers.CharField()
    questions = TestQuestionSerializer(many=True)

    class Meta:
        model = Test
        fields = ["id", "title", "minutes", "questions"]
