from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Review
from apps.shops.models import Shop

@receiver(post_save, sender=Review)
def update_shop_rating(sender, instance, created, **kwargs):
    if created:
        shop = instance.shop
        reviews = shop.review_set.all()
        shop.rating = reviews.aggregate(models.Avg('rating'))['rating__avg']
        shop.save()
