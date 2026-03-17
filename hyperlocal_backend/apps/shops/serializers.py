from rest_framework import serializers
from .models import Shop
from django.contrib.gis.geos import Point

class ShopSerializer(serializers.ModelSerializer):
    class Meta:
        model = Shop
        fields = '__all__'

class NearbyShopSerializer(serializers.ModelSerializer):
    distance = serializers.FloatField()
    class Meta:
        model = Shop
        fields = ['id', 'name', 'location', 'distance', 'rating']
