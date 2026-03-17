from django.urls import path
from .views import CreateReviewView, ShopReviewsView

urlpatterns = [
    path('create/', CreateReviewView.as_view()),
    path('shop/<int:shop_id>/', ShopReviewsView.as_view()),
]
