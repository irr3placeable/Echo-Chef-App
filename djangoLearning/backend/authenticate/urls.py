from django.urls import path
from rest_framework_simplejwt import views as jwt_views
from .views import RegistrationView, checkLogin
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from .views import MyTokenObtainPairView
from .views import get_current_user

urlpatterns = [
    path('token/', MyTokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', jwt_views.TokenRefreshView.as_view(), name='token_refresh'),
    path('registration/', RegistrationView.as_view(), name='register'),
    path('checkLogin/', checkLogin, name='check_login'),  
    path('users/me/', get_current_user, name='current_user'), 
]