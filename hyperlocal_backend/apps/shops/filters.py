from django_filters import rest_framework as filters
from .models import Shop
from django.contrib.gis.measure import D

class NearbyShopFilter(filters.FilterSet):
    lat = filters.NumberFilter(method='filter_lat')
    lng = filters.NumberFilter(method='filter_lng')
    radius = filters.NumberFilter(method='filter_radius')

    def filter_lat(self, queryset, name, value):
        return queryset

    def filter_lng(self, queryset, name, value):
        return queryset

    def filter_radius(self, queryset, name, value):
        # ...distance filtering using PostGIS...
        return queryset

    class Meta:
        model = Shop
        fields = ['lat', 'lng', 'radius']
