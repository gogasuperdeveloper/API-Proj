from rest_framework.views import APIView
from rest_framework.response import Response
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken
import logging

logger = logging.getLogger(__name__)


class RegisterView(APIView):
    def post(self, request):
        username = request.data.get('username')
        email = request.data.get('email')
        password = request.data.get('password')
        password_check = request.data.get('password_check')

        logger.info(f"Registration attempt for username: {username}")

        if not username or not email or not password:
            logger.warning("Registration failed: missing required fields")
            return Response({'error': 'All fields required'}, status=400)

        if password != password_check:
            logger.warning(f"Registration failed: passwords don't match for user {username}")
            return Response({'error': 'Passwords do not match'}, status=400)

        if User.objects.filter(username=username).exists():
            logger.warning(f"Registration failed: username {username} already exists")
            return Response({'error': 'Username exists'}, status=400)

        user = User.objects.create_user(username=username, email=email, password=password)
        logger.info(f"User {username} registered successfully")
        return Response({'message': 'User created', 'username': user.username})


class LoginView(APIView):
    def post(self, request):
        username = request.data.get('username')
        password = request.data.get('password')

        logger.info(f"Login attempt for user: {username}")

        user = authenticate(username=username, password=password)

        if user:
            refresh = RefreshToken.for_user(user)
            logger.info(f"User {username} logged in successfully")
            return Response({
                'access': str(refresh.access_token),
                'refresh': str(refresh)
            })

        logger.warning(f"Login failed: invalid credentials for user {username}")
        return Response({'error': 'Invalid credentials'}, status=401)


class LogoutView(APIView):
    def post(self, request):
        logger.info("Logout request")
        return Response({'message': 'Logged out'})