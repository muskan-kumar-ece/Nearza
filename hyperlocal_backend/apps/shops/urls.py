from django.urls import path
from .views import ShopCRUD, NearbyShopsView

urlpatterns = [
    path('', ShopCRUD.as_view()),
    path('nearby/', NearbyShopsView.as_view()),
]
