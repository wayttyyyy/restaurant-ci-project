from django.test import TestCase
from django.urls import reverse
from .models import Category, Dish  # Переконайся, що назви моделей відповідають коду Учасника 2

class RestaurantMenuTests(TestCase):

    def setUp(self):
        """
        Цей метод запускається перед КОЖНИМ тестом.
        Тут ми створюємо фейкові дані в тестовій базі, щоб було що фільтрувати.
        """
        # Створюємо тестові категорії
        self.cat_pizza = Category.objects.create(name="Піца", slug="pizza")
        self.cat_drinks = Category.objects.create(name="Напої", slug="drinks")
        
        # Створюємо тестові страви
        self.dish_pizza = Dish.objects.create(
            name="Маргарита", 
            description="Класична піца", 
            price=180, 
            category=self.cat_pizza
        )
        self.dish_drink = Dish.objects.create(
            name="Лимонад", 
            description="Освіжаючий напій", 
            price=60, 
            category=self.cat_drinks
        )

    def test_menu_page_status_code(self):
        """Перевірка успішного завантаження сторінки меню"""
        # Робимо імітацію запиту на сторінку
        response = self.client.get(reverse('menu_home'))
        
        # Перевіряємо, чи сервер повернув HTTP 200 OK
        self.assertEqual(response.status_code, 200)
        
        # Перевіряємо, чи на сторінці відображається назва страви
        self.assertContains(response, "Маргарита")

    def test_filter_by_category(self):
        """Перевірка, що фільтрація за категорією працює коректно"""
        # Імітуємо GET-запит із параметром ?category=pizza
        response = self.client.get(reverse('menu_home'), {'category': 'pizza'})
        
        # Піца має бути на сторінці
        self.assertContains(response, "Маргарита")
        # Лимонаду (категорія Напої) бути НЕ повинно
        self.assertNotContains(response, "Лимонад")

    def test_filter_by_max_price(self):
        """Перевірка, що фільтр максимальної ціни відсікає дорогі страви"""
        # Імітуємо GET-запит із параметром ?max_price=100 (шукаємо все, що дешевше 100 грн)
        response = self.client.get(reverse('menu_home'), {'max_price': '100'})
        
        # Лимонад за 60 грн має відобразитися
        self.assertContains(response, "Лимонад")
        # Піца за 180 грн має відсіятися
        self.assertNotContains(response, "Маргарита")
# Create your tests here.
