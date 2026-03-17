from rest_framework import serializers
from .models import DeliveryJob

class DeliveryJobSerializer(serializers.ModelSerializer):
    class Meta:
        model = DeliveryJob
        fields = '__all__'
