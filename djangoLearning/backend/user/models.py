from django.contrib.auth.models import User
from django.db import models

class UserSettings(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='settings')
    voice_enabled = models.BooleanField(default=True)
    text_size = models.CharField(max_length=10, default='medium')  # small, medium, large
    dark_mode = models.BooleanField(default=False)
    notifications_enabled = models.BooleanField(default=True)
    dietary_preferences = models.CharField(max_length=255, blank=True, null=True)  # e.g., vegan, gluten-free
    default_language = models.CharField(max_length=10, default='en')
    autoplay_videos = models.BooleanField(default=False)
    enable_tips = models.BooleanField(default=True)
    units = models.CharField(max_length=10, default='metric')  # or 'imperial'
    preferred_voice = models.CharField(max_length=50, blank=True, null=True)
    speech_speed = models.DecimalField(max_digits=3, decimal_places=1, default=1.0)  # 0.5 to 2.0
    accessibility_profile = models.CharField(max_length=50, blank=True, null=True)  # e.g., 'visual-impaired', 'dyslexia-friendly'
    save_settings_to_cloud = models.BooleanField(default=True)
    auto_save_preferences = models.BooleanField(default=True)

    def __str__(self):
        return f"Settings for {self.user.username}"