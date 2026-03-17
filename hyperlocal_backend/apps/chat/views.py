from rest_framework import generics
from .models import ChatMessage
from .serializers import ChatMessageSerializer

class ChatHistoryView(generics.ListAPIView):
    serializer_class = ChatMessageSerializer

    def get_queryset(self):
        shop_id = self.kwargs.get('shop_id')
        return ChatMessage.objects.filter(shop_id=shop_id)
