from rest_framework import generics
from .models import Order
from .serializers import OrderSerializer
from .services import OrderService

class PlaceOrderView(generics.CreateAPIView):
    serializer_class = OrderSerializer

    def perform_create(self, serializer):
        OrderService.place_order(serializer.validated_data)

class OrderStatusView(generics.RetrieveAPIView):
    serializer_class = OrderSerializer
    queryset = Order.objects.all()

class OrderHistoryView(generics.ListAPIView):
    serializer_class = OrderSerializer

    def get_queryset(self):
        return Order.objects.filter(customer=self.request.user)
