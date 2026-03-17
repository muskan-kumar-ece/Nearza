from rest_framework import generics
from .models import Shop
from .serializers import ShopSerializer, NearbyShopSerializer
from .filters import NearbyShopFilter

class ShopCRUD(generics.ListCreateAPIView):
    queryset = Shop.objects.all()
    serializer_class = ShopSerializer

class NearbyShopsView(generics.ListAPIView):
    serializer_class = NearbyShopSerializer
    filterset_class = NearbyShopFilter

    def get_queryset(self):
        # ...distance filtering logic...
        return Shop.objects.all()
