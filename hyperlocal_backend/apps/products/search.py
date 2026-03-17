from django.contrib.postgres.search import SearchVector
from .models import Product

def cross_shop_search(query):
    return Product.objects.annotate(search=SearchVector('name')).filter(search=query)
