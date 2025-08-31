from django.urls import path
from .views import InitiatePaymentView, CheckPurchaseView, stripe_webhook

urlpatterns = [
    path('payments/initiate/', InitiatePaymentView.as_view(), name='initiate_payment'),
    path('recipes/purchased/<int:recipe_id>/', CheckPurchaseView.as_view(), name='check_purchase'),
    path('payments/webhook/', stripe_webhook, name='stripe_webhook'),
]