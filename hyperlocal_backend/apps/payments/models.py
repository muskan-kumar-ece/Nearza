from django.db import models
from apps.orders.models import Order

class Payment(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE)
    razorpay_id = models.CharField(max_length=100)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20, choices=[('created','Created'),('paid','Paid'),('failed','Failed')])
    created_at = models.DateTimeField(auto_now_add=True)
