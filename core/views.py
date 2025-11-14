from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, permissions
from django.contrib.auth import authenticate
from django.conf import settings
import jwt

from .models import User, Role, BusinessElement, AccessRoleRule

# --- Регистрация пользователя ---
class RegisterView(APIView):
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        data = request.data
        password = data.get('password')
        password_confirm = data.get('password_confirm')
        if password != password_confirm:
            return Response({'error': 'Пароли не совпадают'}, status=status.HTTP_400_BAD_REQUEST)
        try:
            user = User.objects.create_user(
                email=data['email'],
                password=password,
                name=data['name']
            )
            # Присвоить роль "user"
            role, _ = Role.objects.get_or_create(name='user')
            user.roles.add(role)
            return Response({'message': 'Пользователь успешно зарегистрирован'}, status=status.HTTP_201_CREATED)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)


# --- Логин-пользователя с выдачей JWT ---
class LoginView(APIView):
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        email = request.data.get('email')
        password = request.data.get('password')
        user = authenticate(request, email=email, password=password)
        if user is not None and user.is_active:
            payload = {
                'user_id': user.id,
                'email': user.email,
                'roles': [role.name for role in user.roles.all()]
            }
            token = jwt.encode(payload, settings.SECRET_KEY, algorithm='HS256')
            return Response({'token': token})
        return Response({'error': 'Неверные учетные данные'}, status=status.HTTP_401_UNAUTHORIZED)


# --- Логаут пользователя (для JWT — клиент просто удаляет токен) ---
class LogoutView(APIView):
    def post(self, request):
        # JWT аннулируется на клиенте. Можно добавить черный список токенов если требуется.
        return Response({'message': 'Выход выполнен'}, status=status.HTTP_200_OK)


# --- Обновление профиля пользователя ---
class ProfileUpdateView(APIView):
    def put(self, request):
        user = request.user
        name = request.data.get('name')
        if name:
            user.name = name
            user.save()
            return Response({'message': 'Профиль обновлен'}, status=status.HTTP_200_OK)
        return Response({'error': 'Нет новых данных'}, status=status.HTTP_400_BAD_REQUEST)


# --- Мягкое удаление аккаунта ---
class DeleteAccountView(APIView):
    def post(self, request):
        user = request.user
        user.is_active = False
        user.save()
        return Response({'message': 'Аккаунт деактивирован'}, status=status.HTTP_200_OK)


# --- Mock-View для проверки доступа к товарам ---
class ProductMockView(APIView):
    def get(self, request):
        if not request.user or not request.user.is_authenticated:
            return Response({'detail': 'Не аутентифицирован'}, status=status.HTTP_401_UNAUTHORIZED)
        # Проверка прав
        roles = request.user.roles.all()
        try:
            element = BusinessElement.objects.get(name='products')
        except BusinessElement.DoesNotExist:
            return Response({'error': 'Элемент business не найден'}, status=404)
        access = AccessRoleRule.objects.filter(
            role__in=roles,
            business_element=element,
            can_read=True
        ).exists()
        if not access:
            return Response({'detail': 'Доступ запрещён'}, status=status.HTTP_403_FORBIDDEN)
        # Данные-заглушки
        return Response([
            {'id': 1, 'name': 'Товар 1', 'price': 100},
            {'id': 2, 'name': 'Товар 2', 'price': 200},
        ])
