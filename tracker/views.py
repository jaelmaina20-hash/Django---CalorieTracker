from django.shortcuts import render, redirect, get_object_or_404
from .models import Food
from .forms import FoodForm
from django.utils import timezone

def index(request):
    today = timezone.now().date()
    foods = Food.objects.filter(date_added=today)
    total_calories = sum(food.calories for food in foods)

    if request.method == 'POST':
        form = FoodForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = FoodForm()

    return render(request, 'index.html', {
        'foods': foods,
        'total_calories': total_calories,
        'form': form
    })


def delete_food(request, id):
    food = get_object_or_404(Food, id=id)
    food.delete()
    return redirect('index')


def reset_day(request):
    today = timezone.now().date()
    Food.objects.filter(date_added=today).delete()
    return redirect('index')
