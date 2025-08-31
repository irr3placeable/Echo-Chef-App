from django.urls import path
from .views import (
    ConversationListView,
    ConversationMessagesView,
    SendMessageView,
    StartConversationView
)

urlpatterns = [
    path('messages/conversations/', ConversationListView.as_view(), name='conversation_list'),
    path('messages/conversation/<int:conversation_id>/', ConversationMessagesView.as_view(), name='conversation_messages'),
    path('messages/send/', SendMessageView.as_view(), name='send_message'),
    path('messages/start_conversation/', StartConversationView.as_view(), name='start_conversation'),
]