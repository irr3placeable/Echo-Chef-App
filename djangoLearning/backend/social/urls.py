from django.urls import path
from .views import SendFriendRequest, AcceptFriendRequest, SendMessage, Inbox

urlpatterns = [
    path('friend-request/', SendFriendRequest.as_view()),
    path('friend-request/<int:pk>/accept/', AcceptFriendRequest.as_view()),
    path('message/', SendMessage.as_view()),
    path('inbox/', Inbox.as_view()),
]
