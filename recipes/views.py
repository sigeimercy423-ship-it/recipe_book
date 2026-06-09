from django.shortcuts import render
from django.http import Http404

# Sample recipes
RECIPES = [
    {"id": 1, "name": "Spaghetti Carbonara", "category": "Pasta"},
    {"id": 2, "name": "Mango Avocado Salsa", "category": "Snacks"},
    {"id": 3, "name": "Honey Garlic Chicken", "category": "Main"},
]

# Home page
def home(request):
    return render(request, "recipes/home.html", {
        "featured": RECIPES[:3]
    })

# Recipe list page
def recipe_list(request):
    return render(request, "recipes/recipe_list.html", {
        "recipes": RECIPES
    })

# Recipe detail page
def recipe_detail(request, recipe_id):
    recipe = next(
        (recipe for recipe in RECIPES if recipe["id"] == recipe_id),
        None
    )

    if not recipe:
        raise Http404("Recipe not found")

    return render(request, "recipes/recipe_detail.html", {
        "recipe": recipe
    })