from rest_framework import serializers


class SubmissionSerializer(serializers.Serializer):
    # Matches what the app sends. Its score and total are ignored.
    testId = serializers.CharField(max_length=50)
    name = serializers.CharField()
    phone = serializers.CharField()
    school = serializers.CharField()
    answers = serializers.DictField(child=serializers.IntegerField(min_value=0, max_value=3))
    submittedAt = serializers.DateTimeField()

    def validate_answers(self, value):
        if len(value) > 500:
            raise serializers.ValidationError("Too many answers.")
        return value
