from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from django.contrib.auth.models import User
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate, login, logout
from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework_simplejwt.views import TokenObtainPairView
from .serializers import MyTokenObtainPairSerializer


class MyTokenObtainPairView(TokenObtainPairView):
    serializer_class = MyTokenObtainPairSerializer

    
class RegistrationView(APIView):
    authentication_classes = []
    permission_classes = [AllowAny]

    def post(self, request):
        username = request.data.get('username')
        email    = request.data.get('email')
        password = request.data.get('password')

        if not username or not email or not password:
            return Response({"error": "All fields are required."}, status=400)

        if User.objects.filter(username=username).exists():
            return Response({"error": "Username already exists."}, status=400)

        user = User.objects.create_user(username=username, email=email, password=password)
 
        refresh = RefreshToken.for_user(user)
        access  = refresh.access_token
 
        return Response({
            "access": str(access),
            "refresh": str(refresh),
        }, status=201)


@api_view(['GET'])
def checkLogin(request):

    if request.user.is_authenticated:
        return Response({'is_logged_in': True})
    else:
        return Response({'is_logged_in': False})


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_current_user(request):
    user = request.user

    refresh = RefreshToken.for_user(user)
    access = refresh.access_token

    return Response({
        'id': user.id,
        'username': user.username,
        'access': str(access),
        'refresh': str(refresh),
    })


@api_view(['POST'])
def logout(request):
    if request.user.is_authenticated:
        logout(request)
        return Response({'message': 'Logged out successfully.'})
    else:
        return Response({'error': 'User is not logged in.'}, status=401)