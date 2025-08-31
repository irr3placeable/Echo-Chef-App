from django.urls import path
from .views import UserDetailView, ChangePasswordView, UserSettingsView, SearchUserView

urlpatterns = [
    path('profile/', UserDetailView.as_view(), name='user-profile'),
    path('profile/password/', ChangePasswordView.as_view(), name='change-password'),
    path('profile/settings/', UserSettingsView.as_view(), name='user-settings'),
    path('users/search/', SearchUserView.as_view(), name='search_user'),
]