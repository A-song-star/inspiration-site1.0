from rest_framework import serializers
from .models import Inspiration

class InspirationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Inspiration
        fields = ['id', 'title', 'source', 'pain_point', 'solution', 'reference', 'created_at']