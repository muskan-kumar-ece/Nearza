from rest_framework import generics
from .models import DeviceToken
from rest_framework.permissions import IsAuthenticated

class RegisterDeviceTokenView(generics.CreateAPIView):
    queryset = DeviceToken.objects.all()
    permission_classes = [IsAuthenticated]
