import stripe
from django.conf import settings
from django.views.decorators.csrf import csrf_exempt
from django.http import HttpResponse
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import Purchase
from recipes.models import Recipes

stripe.api_key = settings.STRIPE_SECRET_KEY

class InitiatePaymentView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        items = request.data.get('items', [])  # Expect a list of {recipe_id, price}
        if not items:
            return Response({'error': 'At least one item is required'}, status=400)

        line_items = []
        metadata = {'user_id': str(request.user.id), 'recipe_ids': []}

        for item in items:
            recipe_id = item.get('recipe_id')
            price = item.get('price')

            if not recipe_id or not price:
                return Response({'error': 'Recipe ID and price are required for each item'}, status=400)

            try:
                recipe = Recipes.objects.get(id=recipe_id, paid='paid', state='public')
            except Recipes.DoesNotExist:
                return Response({'error': f'Invalid or unavailable recipe ID: {recipe_id}'}, status=404)

            if float(price) != float(recipe.price):
                return Response({'error': f'Price mismatch for recipe ID: {recipe_id}'}, status=400)

            line_items.append({
                'price_data': {
                    'currency': 'cad',
                    'product_data': {'name': recipe.title},
                    'unit_amount': int(float(price) * 100),
                },
                'quantity': 1,
            })
            metadata['recipe_ids'].append(str(recipe_id))

        try:
            session = stripe.checkout.Session.create(
                payment_method_types=['card'],
                line_items=line_items,
                mode='payment',
                success_url='your-app://success',
                cancel_url='your-app://cancel',
                metadata=metadata
            )
            return Response({'payment_url': session.url})
        except Exception as e:
            return Response({'error': str(e)}, status=500)

class CheckPurchaseView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, recipe_id):
        purchased = Purchase.objects.filter(user=request.user, recipe_id=recipe_id).exists()
        return Response({'purchased': purchased})

@csrf_exempt
def stripe_webhook(request):
    payload = request.body
    sig_header = request.META.get('HTTP_STRIPE_SIGNATURE')

    try:
        event = stripe.Webhook.construct_event(
            payload, sig_header, settings.STRIPE_WEBHOOK_SECRET
        )
    except ValueError:
        return HttpResponse(status=400)
    except stripe.error.SignatureVerificationError:
        return HttpResponse(status=400)

    if event['type'] == 'checkout.session.completed':
        session = event['data']['object']
        user_id = session['metadata']['user_id']
        recipe_ids = session['metadata']['recipe_ids']

        try:
            user = User.objects.get(id=user_id)
            for recipe_id in recipe_ids:
                recipe = Recipes.objects.get(id=recipe_id)
                Purchase.objects.get_or_create(
                    user=user,
                    recipe=recipe,
                    defaults={'stripe_session_id': session['id']}
                )
        except (User.DoesNotExist, Recipes.DoesNotExist):
            return HttpResponse(status=400)

    return HttpResponse(status=200)