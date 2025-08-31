from django.db import models
from django.contrib.auth.models import User

class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name

class Recipes(models.Model):
    STATE_CHOICES = [
        ('private', 'private'),
        ('pending', 'pending'),
        ('public',  'public'),
    ]

    PAID_CHOICES = [
        ('paid',   'paid'),
        ('unpaid', 'unpaid'),
    ]

    user         = models.ForeignKey(User, on_delete=models.CASCADE)
    title        = models.CharField(max_length=100)
    description  = models.TextField()
    ingredients  = models.TextField()
    instructions = models.TextField()
    state        = models.CharField(max_length=10,
                                    choices=STATE_CHOICES,
                                    default='private')
    paid         = models.CharField(max_length=10,
                                    choices=PAID_CHOICES,
                                    default='unpaid')
    price        = models.DecimalField(max_digits=10,
                                       decimal_places=2,
                                       default=0.00)
    # New: store the public image URL
    image_url    = models.URLField(blank=True, null=True)
    # New: cook time in minutes
    recipe_time  = models.PositiveIntegerField(default=0,
                                               help_text="Time in minutes")
    categories   = models.ManyToManyField(Category,
                                          related_name='recipes')

    def __str__(self):
        return f"{self.title} - {self.description[:20]}..."