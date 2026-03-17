from django.urls import path
from .views import ChatHistoryView

urlpatterns = [
    path('history/<int:shop_id>/', ChatHistoryView.as_view()),
]
