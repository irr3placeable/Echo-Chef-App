from django.urls import path
from . import views

urlpatterns = [
    path('recipes/', views.userRecipes, name='user_recipes'),
    path('recipes/input/', views.inputRecipe, name='input_recipe'),
    path('recipes/private/', views.displayPrivateRecipes, name='private_recipes'),
    path('recipes/public/', views.displayPublicRecipes, name='public_recipes'),
    path('recipes/community/', views.displayCommunityRecipes, name='community_recipes'),  # New
    path('recipes/recommended/', views.displayReccommendedRecipes, name='recommended_recipes'),
    path('recipes/purchased/', views.purchasedRecipes, name='purchased_recipes'),
    path('categories/', views.get_categories, name='get_categories'),
    path('recipes/<int:recipe_id>/paid/', views.checkIfPaid, name='check_if_paid'),
    path('recipes/pending/', views.displayPendingRecipes, name='pending_recipes'),
]