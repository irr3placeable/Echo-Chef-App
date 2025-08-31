from django.urls import path
from .views import CartAdd, CartList, Checkout, Success, Cancel

urlpatterns = [
    path('cart/add/', CartAdd.as_view(), name='cart-add'),
    path('cart/',       CartList.as_view(), name='cart-list'),
    path('checkout/',   Checkout.as_view(), name='checkout'),
    path('checkout/success/', Success.as_view(), name='checkout-success'),
    path('checkout/cancel/',  Cancel.as_view(),  name='checkout-cancel'),
]