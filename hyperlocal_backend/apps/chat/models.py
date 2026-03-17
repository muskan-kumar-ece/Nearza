from django.db import models
from apps.shops.models import Shop
from apps.users.models import CustomUser

class ChatMessage(models.Model):
    shop = models.ForeignKey(Shop, on_delete=models.CASCADE)
    sender = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    message = models.TextField()
    timestamp = models.DateTimeField(auto_now_add=True)
