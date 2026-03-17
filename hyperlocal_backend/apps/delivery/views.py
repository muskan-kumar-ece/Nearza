from rest_framework import generics
from .models import DeliveryJob
from .serializers import DeliveryJobSerializer

class AvailableJobsView(generics.ListAPIView):
    serializer_class = DeliveryJobSerializer
    queryset = DeliveryJob.objects.filter(status='pending')

class AcceptJobView(generics.UpdateAPIView):
    serializer_class = DeliveryJobSerializer
    queryset = DeliveryJob.objects.all()

class UpdateLocationView(generics.UpdateAPIView):
    serializer_class = DeliveryJobSerializer
    queryset = DeliveryJob.objects.all()
