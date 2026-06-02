from django.shortcuts import render

# Create your views here.
from .models import Category, Dish  # Переконайся, що назви моделей збігаються з кодом Учасника 2

def restaurant_menu_view(request):
    # Отримуємо базові QuerySet з БД
    categories = Category.objects.all()
    dishes = Dish.objects.all()

    # Зчитуємо дані, які користувач ввів у форму (GET-запити)
    selected_category_slug = request.GET.get('category')
    selected_max_price = request.GET.get('max_price')

    # Складна фільтрація: перевіряємо, чи передані параметри
    if selected_category_slug:
        # Фільтруємо страви за slug зв'язаної моделі Категорії
        dishes = dishes.filter(category__slug=selected_category_slug)

    if selected_max_price:
        # Фільтруємо страви, де ціна менша або дорівнює вказаній (lte = less than or equal)
        dishes = dishes.filter(price__lte=selected_max_price)

    # Передаємо відфільтровані дані назад у HTML-шаблон
    context = {
        'categories': categories,
        'dishes': dishes,
    }
    return render(request, 'menu/menu.html', context)