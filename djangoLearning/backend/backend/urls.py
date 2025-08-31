from django.urls import path, include
from django.contrib import admin

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('authenticate.urls')),
    path('api/', include('recipes.urls')),
    path('api/', include('social.urls')),
    path('api/', include('shopping.urls')),
    path('api/', include('user.urls')),
    path('api/', include('imageDetection.urls')),
    path('api/', include('messaging.urls')),
    path('api/', include('payments.urls')),
]