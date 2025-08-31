from django.db import models
from django.contrib.auth.models import User
from recipes.models import Recipes

class Purchase(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='purchases')
    recipe = models.ForeignKey(Recipes, on_delete=models.CASCADE)
    purchased_at = models.DateTimeField(auto_now_add=True)
    stripe_session_id = models.CharField(max_length=255, null=True, blank=True)

    class Meta:
        unique_together = ['user', 'recipe']

    def __str__(self):
        return f"Purchase of {self.recipe.title} by {self.user.username}"