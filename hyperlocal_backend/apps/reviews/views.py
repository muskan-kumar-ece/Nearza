from rest_framework import generics
from .models import Review

class CreateReviewView(generics.CreateAPIView):
    queryset = Review.objects.all()

class ShopReviewsView(generics.ListAPIView):
    def get_queryset(self):
        shop_id = self.kwargs.get('shop_id')
        return Review.objects.filter(shop_id=shop_id)
