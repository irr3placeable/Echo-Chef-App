import stripe
from django.conf import settings
from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response

from recipes.models import Recipes

stripe.api_key = settings.STRIPE_SECRET_KEY

class CartAdd(APIView):
    def post(self, request):
        recipe = get_object_or_404(Recipes, id=request.data.get('recipe_id'))
        cart = request.session.get('cart', [])
        cart.append({
            'title':       recipe.title,
            'description': recipe.description,
            'price':       float(recipe.price),
        })
        request.session['cart'] = cart
        return Response(cart)

class CartList(APIView):
    def get(self, request):
        return Response(request.session.get('cart', []))

class Checkout(APIView):
    def post(self, request):
        cart = request.session.get('cart', [])
        if not cart:
            return Response({'error': 'Cart is empty.'}, status=400)

        line_items = [{
            'price_data': {
                'currency': 'cad',
                'unit_amount': int(item['price'] * 100),
                'product_data': {
                    'name':        item['title'],
                    'description': item['description'],
                },
            },
            'quantity': 1,
        } for item in cart]

        session = stripe.checkout.Session.create(
            payment_method_types=['card'],
            line_items=line_items,
            mode='payment',
            success_url=settings.DOMAIN + '/checkout/success/',
            cancel_url=settings.DOMAIN + '/checkout/cancel/',
        )
        return Response({'checkout_url': session.url})

class Success(APIView):
    def get(self, request):
        request.session['cart'] = []
        return Response({'message': 'Payment succeeded. Cart cleared.'})

class Cancel(APIView):
    def get(self, request):
        return Response({'message': 'Payment canceled.'})
