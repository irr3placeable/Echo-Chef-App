from rest_framework import serializers
from .models import Recipes, Category


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name']


class RecipeSerializer(serializers.ModelSerializer):
    user = serializers.HiddenField(default=serializers.CurrentUserDefault())
    categories = serializers.PrimaryKeyRelatedField(
        many=True,
        queryset=Category.objects.all()
    )
    state_options = serializers.SerializerMethodField()
    paid_options = serializers.SerializerMethodField()
    category_options = serializers.SerializerMethodField()

    image_url = serializers.URLField(required=False, allow_null=True)
    recipe_time = serializers.IntegerField(required=False, default=0)

    class Meta:
        model = Recipes
        fields = [
            'user', 'title', 'description', 'ingredients', 'instructions',
            'state', 'paid', 'price', 'categories', 'image_url', 'recipe_time',
            'state_options', 'paid_options', 'category_options'
        ]
        read_only_fields = ['user', 'state_options', 'paid_options', 'category_options']
        extra_kwargs = {
            'paid': {'required': True},
            'price': {'required': True},
            'state': {'required': False},
        }

    def get_state_options(self, obj):
        return dict(Recipes.STATE_CHOICES)

    def get_paid_options(self, obj):
        return dict(Recipes.PAID_CHOICES)

    def get_category_options(self, obj):
        return [{'id': c.id, 'name': c.name} for c in Category.objects.all()]

    def create(self, validated_data):
        validated_data['state'] = 'pending' if validated_data.get('paid')=='paid' else 'private'
        print("[RecipeSerializer] creating with state=", validated_data['state'])
        return super().create(validated_data)