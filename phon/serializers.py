from rest_framework import serializers
from .models import Phon

class PhonSerializer(serializers.ModelSerializer):
    class Meta:
        model = Phon
        fields = '__all__'
