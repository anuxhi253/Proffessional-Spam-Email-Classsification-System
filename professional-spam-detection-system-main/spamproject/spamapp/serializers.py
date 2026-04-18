from rest_framework import serializers
from .models import ClassificationLog

class ClassificationLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = ClassificationLog
        fields = ['id', 'message', 'prediction', 'confidence', 'created_at']

class SpamInputSerializer(serializers.Serializer):
    message = serializers.CharField(required=True)
