from django.contrib.gis.db import models
from django.contrib.auth import get_user_model

class Shop(models.Model):
    owner = models.ForeignKey(get_user_model(), on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    location = models.PointField()
    address = models.CharField(max_length=255)
    image_url = models.URLField(blank=True, null=True)
    rating = models.FloatField(default=0)

    def __str__(self):
        return self.name
