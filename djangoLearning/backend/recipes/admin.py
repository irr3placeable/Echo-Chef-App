from django.contrib import admin
from .models import Recipes

class RecipeAdmin (admin.ModelAdmin):
    list_display = ('user', 'title', 'description', 'ingredients', 'instructions','state')
    search_fields = ('title', 'description')
    list_filter = ('state',)
    list_editable = ('state'),

admin.site.register(Recipes, RecipeAdmin)