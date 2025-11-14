import jwt
from django.conf import settings
from .models import User

class JWTAuthenticationMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        token = request.headers.get('Authorization')
        if token and token.startswith('Bearer '):
            try:
                payload = jwt.decode(token[7:], settings.SECRET_KEY, algorithms=['HS256'])
                user = User.objects.get(id=payload['user_id'])
                if user.is_active:
                    request.user = user
                else:
                    request.user = None
            except Exception:
                request.user = None
        else:
            request.user = None
        return self.get_response(request)
