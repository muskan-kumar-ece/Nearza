from rest_framework import generics
from .models import Product
from .serializers import ProductSerializer
from .search import CrossShopSearch

class ProductListView(generics.ListAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

class CrossShopSearchView(generics.ListAPIView):
    serializer_class = ProductSerializer

    def get_queryset(self):
        # ...full-text search logic...
        return Product.objects.all()
