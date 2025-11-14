from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import RegisterSerializer, LoginSerializer, UserSerializer
from .models import User, Role, BusinessElement, AccessRoleRule

class RegisterView(APIView):
    # (как в предыдущем примере)

class LoginView(APIView):
    # (как в предыдущем примере)

class UserProfileView(APIView):
    def get(self, request):
        return Response(UserSerializer(request.user).data)

class ProductMockView(APIView):
    # (как в предыдущем примере)

# Дополнительные views: LogoutView, ProfileUpdateView, AdminAccessRuleView
