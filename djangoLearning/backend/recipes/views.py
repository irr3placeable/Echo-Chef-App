from django.shortcuts import render
from .models import Recipes
from .serializer import RecipeSerializer
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status
from .models import Category
from .serializer import CategorySerializer
from rest_framework.permissions import IsAuthenticated
from payments.models import Purchase

@api_view(['GET'])
def userRecipes(request):
    recipeType = request.query_params.get('type', 'user')

    if recipeType == 'public':
        recipes = Recipes.objects.filter(state='public')
    else:
        recipes = Recipes.objects.filter(user=request.user)

    serializer = RecipeSerializer(recipes, many=True)
    return Response(serializer.data)

@api_view(['POST'])
def inputRecipe(request):
    if request.method == 'POST':
        serializer = RecipeSerializer(data=request.data, context={'request': request})
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
def get_categories(request):
    categories = Category.objects.all()
    serializer = CategorySerializer(categories, many=True)
    return Response(serializer.data)

@api_view(['GET'])
def displayPrivateRecipes(request):
    private_recipes = Recipes.objects.filter(user=request.user, state='private')
    serializer = RecipeSerializer(private_recipes, many=True)
    return Response(serializer.data)

@api_view(['GET'])
def displayPublicRecipes(request):
    public_recipes = Recipes.objects.filter(state='public')
    serializer = RecipeSerializer(public_recipes, many=True)
    return Response(serializer.data)

@api_view(['GET'])
def displayCommunityRecipes(request):
    community_recipes = Recipes.objects.filter(state='public').exclude(user=request.user)
    serializer = RecipeSerializer(community_recipes, many=True)
    return Response(serializer.data)

@api_view(['GET'])
def displayReccommendedRecipes(request):
    recommended = Recipes.objects.filter(state='public').order_by('-id')[:5]
    serializer = RecipeSerializer(recommended, many=True)
    return Response(serializer.data)

@api_view(['GET'])
def checkIfPaid(request, recipe_id):
    try:
        recipe = Recipes.objects.get(id=recipe_id)
        is_paid = recipe.paid == 'paid'
        is_purchased = False
        if request.user.is_authenticated:
            is_purchased = Purchase.objects.filter(user=request.user, recipe_id=recipe_id).exists()
        return Response({'paid_status': is_paid, 'purchased': is_purchased})
    except Recipes.DoesNotExist:
        return Response({"detail": "Recipe not found."}, status=status.HTTP_404_NOT_FOUND)
    
@api_view(['GET'])
def displayPendingRecipes(request):
    # assuming your model has state='pending'
    pending = Recipes.objects.filter(user=request.user, state='pending')
    serializer = RecipeSerializer(pending, many=True)
    return Response(serializer.data)

@api_view(['GET'])
def purchasedRecipes(request):
    if not request.user.is_authenticated:
        return Response({'error': 'Authentication required'}, status=status.HTTP_401_UNAUTHORIZED)
    
    purchases = Purchase.objects.filter(user=request.user).select_related('recipe')
    recipes = [purchase.recipe for purchase in purchases]
    serializer = RecipeSerializer(recipes, many=True)
    return Response(serializer.data)