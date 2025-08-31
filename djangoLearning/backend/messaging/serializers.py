from rest_framework import serializers
from .models import Conversation, Message
from django.contrib.auth.models import User

class MessageSerializer(serializers.ModelSerializer):
    sender = serializers.CharField(source='sender.username')

    class Meta:
        model = Message
        fields = ['id', 'sender', 'content', 'timestamp']

class ConversationSerializer(serializers.ModelSerializer):
    user = serializers.SerializerMethodField()

    class Meta:
        model = Conversation
        fields = ['id', 'user']  # Explicitly include 'id'

    def get_user(self, obj):
        user = self.context['request'].user
        other_user = obj.participants.exclude(id=user.id).first()
        return other_user.username if other_user else ''