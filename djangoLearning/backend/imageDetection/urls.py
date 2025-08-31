from django.urls import path
from .views import analyzeFoodImage  # Import the function-based view

urlpatterns = [
    path('analyze/', analyzeFoodImage, name='analyze-image'),  # No .as_view() here for function-based views
]
