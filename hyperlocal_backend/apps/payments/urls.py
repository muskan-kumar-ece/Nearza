from django.urls import path
from .views import CreateOrderView, VerifyPaymentView, WebhookView

urlpatterns = [
    path('create/', CreateOrderView.as_view()),
    path('verify/', VerifyPaymentView.as_view()),
    path('webhook/', WebhookView.as_view()),
]
