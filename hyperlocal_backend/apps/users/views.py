from rest_framework import generics, permissions
from .serializers import RegisterSerializer, LoginSerializer, ProfileSerializer
from .models import CustomUser
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken
from .permissions import RolePermission

class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]

class LoginView(generics.GenericAPIView):
    serializer_class = LoginSerializer
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        # ...login logic...
        return Response({'token': 'jwt-token'})

class RefreshTokenView(generics.GenericAPIView):
    def post(self, request):
        # ...refresh logic...
        return Response({'token': 'new-jwt-token'})

class ProfileView(generics.RetrieveUpdateAPIView):
    serializer_class = ProfileSerializer
    permission_classes = [permissions.IsAuthenticated, RolePermission]

    def get_object(self):
        return self.request.user
