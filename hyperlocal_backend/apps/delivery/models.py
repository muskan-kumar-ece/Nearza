from django.db import models
from apps.orders.models import Order
from apps.users.models import CustomUser

class DeliveryJob(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE)
    partner = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    pickup_coords = models.CharField(max_length=100)
    drop_coords = models.CharField(max_length=100)
    status = models.CharField(max_length=20, choices=[('pending','Pending'),('accepted','Accepted'),('picked','Picked'),('delivered','Delivered')])
    updated_at = models.DateTimeField(auto_now=True)
