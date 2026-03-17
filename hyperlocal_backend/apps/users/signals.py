from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import CustomUser
from apps.notifications.services import send_welcome_notification

@receiver(post_save, sender=CustomUser)
def send_welcome(sender, instance, created, **kwargs):
    if created:
        send_welcome_notification(instance)
