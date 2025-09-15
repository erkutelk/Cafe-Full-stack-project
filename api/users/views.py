from rest_framework import generics
from django.contrib.auth import get_user_model
from .serializers import RegisterSerializer
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

User = get_user_model()

class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer





class MeView(APIView):
    permission_classes = [IsAuthenticated]
    # permission_classes = [IsAuthenticated] sadece giriş yapan kullanıcılar gözüksün

    def get(self, request):
        serializer = RegisterSerializer(request.user)
        return Response(serializer.data)
