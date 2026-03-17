from rest_framework import generics
from .models import Payment
from .serializers import PaymentSerializer
from .services import RazorpayService

class CreateOrderView(generics.CreateAPIView):
    serializer_class = PaymentSerializer

class VerifyPaymentView(generics.GenericAPIView):
    def post(self, request):
        # ...verify logic...
        pass

class WebhookView(generics.GenericAPIView):
    def post(self, request):
        # ...webhook logic...
        pass
