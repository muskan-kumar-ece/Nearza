from django.urls import path
from .views import PlaceOrderView, OrderStatusView, OrderHistoryView

urlpatterns = [
    path('place/', PlaceOrderView.as_view()),
    path('status/<int:pk>/', OrderStatusView.as_view()),
    path('history/', OrderHistoryView.as_view()),
]
