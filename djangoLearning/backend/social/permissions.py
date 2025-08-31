from rest_framework.permissions import BasePermission
from .models import FriendRequest

class IsFriend(BasePermission):
    def has_permission(self, request, view):
        if request.method == 'POST':
            recipient_id = request.data.get('recipient')
            return FriendRequest.objects.filter(
                from_user=request.user, to_user_id=recipient_id, accepted=True
            ).exists() or FriendRequest.objects.filter(
                from_user_id=recipient_id, to_user=request.user, accepted=True
            ).exists()
        return True
